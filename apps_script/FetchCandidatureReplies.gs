/**
 * FetchCandidatureReplies.gs
 *
 * Webapp Apps Script qui lit les réponses reçues aux candidatures dans Gmail
 * et les retourne en JSON, avec tentative de rapprochement par domaine expéditeur.
 *
 * Usage (POST) :
 *   {
 *     "secret": "...",
 *     "days": 90,
 *     "max_results": 100,
 *     "employer_domains": ["intradef.gouv.fr", "finances.gouv.fr"]  // optionnel
 *   }
 *
 * Réponse :
 *   {
 *     "ok": true,
 *     "count": 5,
 *     "emails": [
 *       {
 *         "id", "thread_id", "subject", "sender", "date",
 *         "snippet", "body_text",
 *         "matched_domain"  // null ou le domaine employeur qui a matché
 *       }, ...
 *     ]
 *   }
 *
 * Déploiement :
 *   1. Ouvrir https://script.google.com/ → New project
 *   2. Coller ce fichier dans Code.gs, sauvegarder
 *   3. Project Settings → Script properties → Add property
 *      Key : SECRET    Value : <même valeur que APPS_SCRIPT_SECRET dans .env>
 *   4. Deploy → New deployment → Web app
 *      - Execute as : Me
 *      - Who has access : Anyone
 *   5. Copier l'URL et l'ajouter dans .env :
 *        APPS_SCRIPT_REPLIES_URL=https://script.google.com/macros/s/.../exec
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

    var days = parseInt(payload.days) || 90;
    var maxResults = parseInt(payload.max_results) || 100;
    var employerDomains = payload.employer_domains || [];

    // Requête Gmail : emails reçus en rapport avec des candidatures
    // Exclut mes propres envois, cherche les réponses RH/recruteurs
    var query = buildQuery_(days, employerDomains);
    var threads = GmailApp.search(query, 0, maxResults);

    var emails = [];
    for (var i = 0; i < threads.length; i++) {
      var messages = threads[i].getMessages();
      for (var j = 0; j < messages.length; j++) {
        var msg = messages[j];

        // Ignorer mes propres messages (envoyés par moi)
        if (isFromMe_(msg)) continue;

        var sender = msg.getFrom();
        var matched = matchDomain_(sender, employerDomains);

        emails.push({
          id: msg.getId(),
          thread_id: threads[i].getId(),
          subject: msg.getSubject(),
          sender: sender,
          date: msg.getDate().toISOString(),
          snippet: msg.getPlainBody().substring(0, 300),
          body_text: msg.getPlainBody(),
          matched_domain: matched,
          is_unread: msg.isUnread(),
        });
      }
    }

    // Tri antéchronologique
    emails.sort(function(a, b) {
      return new Date(b.date) - new Date(a.date);
    });

    return json_({ ok: true, count: emails.length, emails: emails });
  } catch (err) {
    return json_({ ok: false, error: String(err), stack: err.stack || null });
  }
}

/**
 * Construit la requête Gmail selon les domaines employeurs fournis.
 * Si des domaines sont fournis, cherche les emails venant de ces domaines.
 * Sinon, cherche les patterns génériques de réponse à candidature.
 */
function buildQuery_(days, employerDomains) {
  var base = 'in:inbox newer_than:' + days + 'd';

  if (employerDomains && employerDomains.length > 0) {
    // Chercher depuis ces domaines + patterns génériques
    var domainParts = employerDomains.map(function(d) { return 'from:' + d; });
    var subjectPatterns = [
      'subject:candidature',
      'subject:entretien',
      'subject:recrutement',
      'subject:"votre profil"',
      'subject:"votre candidature"',
      'subject:offre',
    ];
    var fromPart = '(' + domainParts.join(' OR ') + ')';
    var subjectPart = '(' + subjectPatterns.join(' OR ') + ')';
    // Emails venant des domaines employeurs OU emails de candidature génériques
    return base + ' (' + fromPart + ' OR ' + subjectPart + ')';
  }

  // Sans domaines : patterns sujet + expéditeurs connus (ATS publics, RH)
  return base + ' (' +
    'subject:candidature OR subject:entretien OR subject:recrutement OR ' +
    'subject:"votre profil" OR subject:"votre candidature" OR ' +
    'subject:"nous avons bien reçu" OR subject:offre OR ' +
    'from:choisirleservicepublic.gouv.fr OR from:noreply@pole-emploi.fr OR ' +
    'from:recrutement OR from:rh OR from:drh' +
    ')';
}

/**
 * Vérifie si le message a été envoyé par l'utilisateur courant.
 */
function isFromMe_(msg) {
  var from = msg.getFrom().toLowerCase();
  var me = Session.getActiveUser().getEmail().toLowerCase();
  return from.indexOf(me) !== -1;
}

/**
 * Retourne le domaine de l'expéditeur s'il figure dans la liste, sinon null.
 */
function matchDomain_(sender, domains) {
  if (!domains || domains.length === 0) return null;
  var s = sender.toLowerCase();
  for (var i = 0; i < domains.length; i++) {
    if (s.indexOf(domains[i].toLowerCase()) !== -1) {
      return domains[i];
    }
  }
  return null;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * Test local depuis l'éditeur Apps Script.
 */
function testFetchCandidatureReplies() {
  var secret = PropertiesService.getScriptProperties().getProperty('SECRET');
  var result = doPost({
    postData: {
      contents: JSON.stringify({
        secret: secret,
        days: 90,
        employer_domains: ['gouv.fr', 'finances.gouv.fr'],
      }),
    },
  });
  Logger.log(result.getContent());
}
