---
name: welcometothejungle-search
description: Rechercher et extraire des offres d'emploi IA/tech du secteur privé sur welcometothejungle.com via Playwright. Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres privées sur WTTJ (avec mots-clés, localisation, filtres), en amont du scoring secteur prive.
---

# Recherche d'offres Welcome to the Jungle (privé)

Découverte d'offres privées sur WTTJ, en amont du pipeline (scoring `--secteur prive`).
La candidature elle-même (login + modale) est documentée dans `lancer-recherche-fp`.

## IMPORTANT — contraintes vérifiées (2026-05-18)

- **Login obligatoire** même pour parcourir : `/fr/jobs` non authentifié → redirige
  vers `/fr/authenticate/signin`. Auth = handoff manuel (cf.
  [[feedback-franceconnect-handoff]] pour la philosophie). Cookies persistants
  sur la session.
- **La recherche large `/fr/jobs?query=...&aroundQuery=...` ne fonctionne PAS**
  en pilotage : sert une page funnel marketing (« Trouvez LE job en 3 étapes »),
  liste jamais rendue (anti-bot). Le compteur « N jobs » vient d'un backend
  Algolia côté client.
- **Méthode viable : `/fr/jobs-matches`** (matching personnalisé authentifié).
  Rend réellement les offres dans le DOM, mais **contraint par les préférences
  d'onboarding** (localisation, télétravail, séniorité, salaire) → volume réduit
  par intitulé. Élargir d'abord les préférences (lieu = France, télétravail) via
  handoff pour augmenter le volume.

## Procédure (jobs-matches)

1. Handoff : l'utilisateur se connecte et complète/élargit ses préférences
   d'onboarding (lieu France, télétravail), puis confirme.
2. `browser_navigate` vers `https://www.welcometothejungle.com/fr/jobs-matches`,
   `browser_wait_for` 3s.
3. Ouvrir l'éditeur du filtre intitulé : cliquer le **chip** dont le texte = la
   valeur `futureRole` courante (ex. « Machine Learning »). L'input
   `[data-testid="filter-form-future-role-input"]` devient visible.
4. Régler la valeur (texte libre, mais utiliser un **libellé large reconnu** ;
   les termes de niche comme « MLOps » renvoient 0 — préférer « Machine
   Learning », « Data Scientist », « Head of AI », « CTO », « Architecte »).
   Via `browser_type` sur l'input visible, OU en JS avec le setter natif :
   `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value')
   .set.call(input,val); input.dispatchEvent(new Event('input',{bubbles:true}))`.
5. Cliquer le bouton **« Enregistrer »** visible. `browser_wait_for` 3s.
6. Extraire :

```js
() => {
  const seen=new Set(), out=[];
  document.querySelectorAll('a[href*="/companies/"][href*="/jobs/"]').forEach(a=>{
    const url=a.href.split('?')[0];
    if(seen.has(url))return; seen.add(url);
    out.push(url);
  });
  const cnt=(document.body.innerText.match(/\d[\d\s]*\s*jobs?/i)||[])[0]||null;
  return {count:cnt, urls:out};
}
```

7. Le **titre est dans le slug d'URL** (`/jobs/<slug>_<lieu>_<id>`) : suffisant
   pour le pass 1. Pour le pass 2, charger la page offre et extraire la
   description (`main` ou `[data-testid="job-section-description"]`).
8. Émettre une ligne JSON par offre :
   `{"url","titre","employeur","domaine","lieu","source":"wttj","secteur":"prive"}`.
9. Itérer les intitulés voulus (répéter 3→6), agréger, dédoublonner par URL.

## Canal de candidature

Jamais d'email. Compte WTTJ + modale par offre (cf. [[lancer-recherche-fp]],
section « Dépôt handoff WTTJ »).

## Pièges connus

1. `/fr/jobs?query=` = funnel anti-bot, inutilisable → toujours `/fr/jobs-matches`.
2. `futureRole` est un libellé large, pas une recherche plein-texte : termes de
   niche = 0 résultat.
3. Volume contraint par les préférences d'onboarding : élargir d'abord.
4. Extraction `info`/carte peu fiable (conteneur commun) : se fier au **slug
   d'URL** pour le titre, pas au texte de carte.
5. Offre retirée : 404 / redirigée → classer `refusé`.
