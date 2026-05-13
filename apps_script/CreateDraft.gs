/**
 * CreateDraft.gs
 *
 * Webapp Apps Script qui cree un draft Gmail avec pieces jointes PDF.
 * Recoit en POST un JSON : { to, subject, body, attachments: [{filename, content_b64, mime_type}] }
 * Retourne { ok, draft_id, draft_url, attachments_count }
 *
 * Deploiement (UNE SEULE FOIS) :
 *   1. Ouvrir https://script.google.com/
 *   2. New project, coller ce fichier dans Code.gs, sauvegarder
 *   3. Deploy > New deployment > type "Web app"
 *      - Execute as : "Me"
 *      - Who has access : "Only myself"
 *   4. Copier l'URL et la coller dans .env  : APPS_SCRIPT_DRAFT_URL=...
 *   5. Autoriser les scopes Gmail quand demande
 */

function doPost(e) {
  try {
    const payload = JSON.parse(e.postData.contents);

    if (!payload.to || !payload.subject) {
      return json_({ ok: false, error: 'Missing required fields: to, subject' });
    }

    const attachments = (payload.attachments || []).map(function(a) {
      const bytes = Utilities.base64Decode(a.content_b64);
      return Utilities.newBlob(bytes, a.mime_type || 'application/pdf', a.filename || 'attachment.pdf');
    });

    const draft = GmailApp.createDraft(
      Array.isArray(payload.to) ? payload.to.join(',') : payload.to,
      payload.subject,
      payload.body || '',
      {
        attachments: attachments,
        cc: payload.cc || undefined,
        bcc: payload.bcc || undefined,
        replyTo: payload.reply_to || undefined,
      }
    );

    return json_({
      ok: true,
      draft_id: draft.getId(),
      draft_url: 'https://mail.google.com/mail/u/0/#drafts/' + draft.getId(),
      attachments_count: attachments.length,
    });
  } catch (err) {
    return json_({ ok: false, error: String(err), stack: err.stack || null });
  }
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Test local depuis l'editeur Apps Script.
 * Run > testCreateDraft  -> cree un draft test avec un PDF de 1 page.
 */
function testCreateDraft() {
  const fakePdf = Utilities.base64Encode('dummy pdf content');
  const result = doPost({
    postData: {
      contents: JSON.stringify({
        to: Session.getActiveUser().getEmail(),
        subject: 'Test draft Apps Script',
        body: 'Ceci est un test.',
        attachments: [{
          filename: 'test.pdf',
          content_b64: fakePdf,
          mime_type: 'application/pdf',
        }],
      }),
    },
  });
  Logger.log(result.getContent());
}
