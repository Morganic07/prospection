/**
 * FetchAttachment.gs
 *
 * Webapp Apps Script qui récupère une pièce jointe d'un email Gmail,
 * la sauvegarde dans un dossier Drive et retourne le file ID Drive.
 *
 * Usage (POST) :
 *   {
 *     "secret": "...",
 *     "message_id": "19e63250a6002b32",   // ID Gmail du message
 *     "filename": "UpSlide-Candidate-Handbook.pdf"  // optionnel, sinon prend la 1ère PJ
 *   }
 *
 * Réponse :
 *   { "ok": true, "drive_file_id": "...", "filename": "...", "mime_type": "..." }
 *
 * Déploiement :
 *   1. Dans le projet Apps Script existant, ajouter ce fichier (+ → Script)
 *   2. Renommer en FetchAttachment.gs
 *   3. Deploy → Manage deployments → mettre à jour le déploiement existant
 *      (pas besoin de nouveau déploiement si le projet est déjà publié)
 *
 * Note : les PJ sont sauvegardées dans un dossier "Claude-Attachments" à la
 * racine de Drive. Le dossier est créé automatiquement s'il n'existe pas.
 */

var DRIVE_FOLDER_NAME = 'Claude-Attachments';

function doPost(e) {
  try {
    if (!e || !e.postData || !e.postData.contents) {
      return json_att({ ok: false, error: 'Missing postData' });
    }

    var payload;
    try {
      payload = JSON.parse(e.postData.contents);
    } catch (err) {
      return json_att({ ok: false, error: 'Invalid JSON: ' + String(err) });
    }

    var expectedSecret = PropertiesService.getScriptProperties().getProperty('SECRET');
    if (!expectedSecret || !payload.secret || payload.secret !== expectedSecret) {
      return json_att({ ok: false, error: 'Unauthorized' });
    }

    if (!payload.message_id) {
      return json_att({ ok: false, error: 'Missing message_id' });
    }

    var msg = GmailApp.getMessageById(payload.message_id);
    if (!msg) {
      return json_att({ ok: false, error: 'Message not found: ' + payload.message_id });
    }

    var attachments = msg.getAttachments();
    if (!attachments || attachments.length === 0) {
      return json_att({ ok: false, error: 'No attachments found in this message' });
    }

    // Sélectionner la PJ par nom si fourni, sinon prendre la première
    var target = null;
    if (payload.filename) {
      for (var i = 0; i < attachments.length; i++) {
        if (attachments[i].getName() === payload.filename) {
          target = attachments[i];
          break;
        }
      }
      if (!target) {
        var names = attachments.map(function(a) { return a.getName(); });
        return json_att({ ok: false, error: 'Attachment "' + payload.filename + '" not found. Available: ' + names.join(', ') });
      }
    } else {
      target = attachments[0];
    }

    // Récupérer ou créer le dossier Drive
    var folder = getOrCreateFolder_(DRIVE_FOLDER_NAME);

    // Supprimer l'ancien fichier du même nom s'il existe (évite les doublons)
    var existing = folder.getFilesByName(target.getName());
    while (existing.hasNext()) {
      existing.next().setTrashed(true);
    }

    // Sauvegarder dans Drive
    var file = folder.createFile(target);

    return json_att({
      ok: true,
      drive_file_id: file.getId(),
      filename: file.getName(),
      mime_type: file.getMimeType(),
      size_bytes: file.getSize(),
    });

  } catch (err) {
    return json_att({ ok: false, error: String(err), stack: err.stack || null });
  }
}

function getOrCreateFolder_(name) {
  var folders = DriveApp.getFoldersByName(name);
  if (folders.hasNext()) return folders.next();
  return DriveApp.createFolder(name);
}

function json_att(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Test local depuis l'éditeur Apps Script.
 * Remplacer message_id et filename par les valeurs souhaitées.
 */
function testFetchAttachment() {
  var secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  var result = doPost({
    postData: {
      contents: JSON.stringify({
        secret: secret,
        message_id: '19e63250a6002b32',      // UpSlide - email Hawa Timera
        filename: 'UpSlide-Candidate-Handbook.pdf',
      }),
    },
  });
  Logger.log(result.getContent());
}
