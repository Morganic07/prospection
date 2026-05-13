/**
 * CreateDraft.gs
 *
 * Webapp Apps Script qui cree un draft Gmail avec pieces jointes PDF.
 * Recoit en POST un JSON : { secret, to, subject, body, [html_body], attachments: [{filename, content_b64, mime_type}] }
 * Retourne { ok, draft_id, draft_url, attachments_count }
 *
 * Deploiement (UNE SEULE FOIS) :
 *   1. Ouvrir https://script.google.com/
 *   2. New project, coller ce fichier dans Code.gs, sauvegarder
 *   3. Project Settings (engrenage) > Script Properties > Add property
 *      Key : SECRET    Value : <token aleatoire long, ex genere par
 *      `python3 -c "import secrets; print(secrets.token_urlsafe(32))"`>
 *   4. Deploy > New deployment > type "Web app"
 *      - Execute as : "Me"
 *      - Who has access : "Anyone"  (necessite pour POST depuis Python ;
 *        le secret partage protege l'endpoint)
 *   5. Copier l'URL et coller dans .env :
 *        APPS_SCRIPT_DRAFT_URL=...
 *        APPS_SCRIPT_SECRET=<meme valeur que dans Script Properties>
 *   6. Autoriser les scopes Gmail quand demande
 */

function doPost(e) {
  try {
    // Validation : postData present
    if (!e || !e.postData || !e.postData.contents) {
      return json_({ ok: false, error: 'Missing postData' });
    }

    // Validation : JSON parseable
    var payload;
    try {
      payload = JSON.parse(e.postData.contents);
    } catch (parseErr) {
      return json_({ ok: false, error: 'Invalid JSON: ' + String(parseErr) });
    }

    // Validation : secret partage. Stocke dans Script Properties (jamais dans le code).
    var expectedSecret = PropertiesService.getScriptProperties().getProperty('SECRET');
    if (!expectedSecret) {
      return json_({ ok: false, error: 'Server misconfigured: SECRET not set in Script Properties' });
    }
    if (!payload.secret || payload.secret !== expectedSecret) {
      return json_({ ok: false, error: 'Unauthorized: invalid or missing secret' });
    }

    // Validation : champs obligatoires
    var to = payload.to;
    if (!to || (Array.isArray(to) ? to.length === 0 : String(to).trim() === '')) {
      return json_({ ok: false, error: 'Missing or empty field: to' });
    }
    if (!payload.subject || String(payload.subject).trim() === '') {
      return json_({ ok: false, error: 'Missing or empty field: subject' });
    }

    // Validation : attachments (si fourni, doit etre un tableau valide)
    if (payload.attachments !== undefined && payload.attachments !== null) {
      if (!Array.isArray(payload.attachments)) {
        return json_({ ok: false, error: 'attachments must be an array' });
      }
      for (var i = 0; i < payload.attachments.length; i++) {
        var a = payload.attachments[i];
        if (!a.filename || String(a.filename).trim() === '') {
          return json_({ ok: false, error: 'Attachment at index ' + i + ' missing filename' });
        }
        if (!a.content_b64 || String(a.content_b64).trim() === '') {
          return json_({ ok: false, error: 'Attachment at index ' + i + ' missing content_b64' });
        }
      }
    }

    var attachments = (payload.attachments || []).map(function(a) {
      var bytes = Utilities.base64Decode(a.content_b64);
      return Utilities.newBlob(bytes, a.mime_type || 'application/pdf', a.filename || 'attachment.pdf');
    });

    // Construction des options du draft
    var draftOptions = {
      attachments: attachments,
      cc: payload.cc || undefined,
      bcc: payload.bcc || undefined,
      replyTo: payload.reply_to || undefined,
    };

    // Support du corps HTML (rendu Markdown converti cote Python)
    if (payload.html_body) {
      draftOptions.htmlBody = payload.html_body;
    }

    var draft = GmailApp.createDraft(
      Array.isArray(payload.to) ? payload.to.join(',') : payload.to,
      payload.subject,
      payload.body || '',
      draftOptions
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
  const secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  const result = doPost({
    postData: {
      contents: JSON.stringify({
        secret: secret,
        to: Session.getActiveUser().getEmail(),
        subject: 'Test draft Apps Script',
        body: 'Ceci est un test.',
        html_body: '<p>Ceci est un <strong>test</strong>.</p>',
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
