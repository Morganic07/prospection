/**
 * FetchMaltEmails.gs
 *
 * Webapp Apps Script qui lit les emails de notification Malt dans Gmail
 * et retourne les données parsées en JSON.
 *
 * Usage (POST) :
 *   { "secret": "...", "days": 30 }
 *
 * Réponse :
 *   { "ok": true, "emails": [ { "id", "subject", "date", "sender",
 *                               "snippet", "body_text", "body_html" }, ... ] }
 *
 * Déploiement :
 *   1. Ouvrir https://script.google.com/ → New project
 *   2. Coller ce fichier dans Code.gs, sauvegarder
 *   3. Project Settings → Script properties → Add property
 *      Key : SECRET    Value : <même token que APPS_SCRIPT_SECRET dans .env>
 *      (ou générer un nouveau secret dédié et l'ajouter dans .env comme
 *       APPS_SCRIPT_MALT_SECRET + APPS_SCRIPT_MALT_URL)
 *   4. Deploy → New deployment → Web app
 *      - Execute as : Me
 *      - Who has access : Anyone
 *   5. Copier l'URL et l'ajouter dans .env :
 *        APPS_SCRIPT_MALT_URL=https://script.google.com/macros/s/.../exec
 */

function doPost(e) {
  try {
    if (!e || !e.postData || !e.postData.contents) {
      return json_({ ok: false, error: 'Missing postData' });
    }

    var payload;
    try {
      payload = JSON.parse(e.postData.contents);
    } catch (err) {
      return json_({ ok: false, error: 'Invalid JSON: ' + String(err) });
    }

    // Vérification du secret partagé
    var expectedSecret = PropertiesService.getScriptProperties().getProperty('SECRET');
    if (!expectedSecret) {
      return json_({ ok: false, error: 'Server misconfigured: SECRET not set' });
    }
    if (!payload.secret || payload.secret !== expectedSecret) {
      return json_({ ok: false, error: 'Unauthorized: invalid or missing secret' });
    }

    var days = parseInt(payload.days) || 30;
    var maxResults = parseInt(payload.max_results) || 50;

    // Requête Gmail : emails de malt.com ou malt.fr des N derniers jours
    var query = '(from:malt.com OR from:malt.fr) newer_than:' + days + 'd';
    var threads = GmailApp.search(query, 0, maxResults);

    var emails = [];
    for (var i = 0; i < threads.length; i++) {
      var messages = threads[i].getMessages();
      for (var j = 0; j < messages.length; j++) {
        var msg = messages[j];
        emails.push({
          id: msg.getId(),
          thread_id: threads[i].getId(),
          subject: msg.getSubject(),
          sender: msg.getFrom(),
          date: msg.getDate().toISOString(),
          snippet: msg.getPlainBody().substring(0, 200),
          body_text: msg.getPlainBody(),
          body_html: msg.getBody(),
        });
      }
    }

    return json_({ ok: true, count: emails.length, emails: emails });
  } catch (err) {
    return json_({ ok: false, error: String(err), stack: err.stack || null });
  }
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Test local depuis l'éditeur Apps Script.
 */
function testFetchMaltEmails() {
  var secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  var result = doPost({
    postData: {
      contents: JSON.stringify({ secret: secret, days: 90 }),
    },
  });
  Logger.log(result.getContent());
}
