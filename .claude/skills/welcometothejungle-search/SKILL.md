---
name: welcometothejungle-search
description: Rechercher et extraire des offres d'emploi IA/tech du secteur privé sur welcometothejungle.com via Playwright. Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres privées sur WTTJ (avec mots-clés, localisation, filtres), en amont du scoring secteur prive.
---

# Recherche d'offres Welcome to the Jungle (privé)

Découverte d'offres privées sur WTTJ, en amont du pipeline (scoring `--secteur prive`).
La candidature elle-même (login + modale) est documentée dans `lancer-recherche-fp`.

## URL de recherche

Construire directement l'URL, ne pas piloter le champ de recherche UI :

```
https://www.welcometothejungle.com/fr/jobs?query=<MOTS>&aroundQuery=<LIEU>&page=<N>
```

- `query` : mots-clés encodés (ex. `intelligence%20artificielle`, `MLOps`, `LLM`)
- `aroundQuery` : localisation encodée (ex. `Paris%2C%20France`) ; omettre pour France entière
- `page` : pagination 1..N

## Extraction des cartes (Playwright)

`browser_navigate` vers l'URL, accepter le bandeau cookies si présent, puis
`browser_evaluate` :

```js
() => [...document.querySelectorAll('a[href*="/jobs/"]')]
  .map(a => {
    const card = a.closest('li,article,div[class*=ais-Hits]') || a;
    const t = card.innerText.replace(/\s+/g,' ').trim();
    return { url: a.href.split('?')[0], bloc: t.slice(0,200) };
  })
  .filter(o => /\/companies\/.+\/jobs\//.test(o.url));
```

Déduire de `bloc` : `titre`, `employeur`, `lieu`, `contrat`. Émettre une ligne
JSON par offre :
`{"url","titre","employeur","domaine","lieu","source":"wttj","secteur":"prive"}`.

## Description complète d'une offre

Pour le pass 2 agent, charger la page offre et extraire le texte :

```js
() => {
  const m = document.querySelector('[data-testid="job-section-description"]')
        || document.querySelector('main');
  return m ? m.innerText.replace(/\s+/g,' ').trim().slice(0, 6000) : '';
}
```

## Canal de candidature

Les offres WTTJ ne passent **jamais par email**. La candidature exige un
**compte WTTJ + une modale par offre** (login obligatoire : le bouton
« Postuler » d'un visiteur non connecté redirige vers `/authenticate/signin`).
Procédure de dépôt : voir [[lancer-recherche-fp]] section « Dépôt handoff WTTJ ».

## Pièges connus

1. Page SPA Algolia : attendre le rendu (`browser_wait_for` 2s) avant extraction.
2. Pagination : une `page` au-delà du dernier résultat renvoie une **liste vide**
   → condition d'arrêt de la pagination (ne pas boucler indéfiniment).
3. Offre retirée : page 404 ou redirigée vers la page entreprise → classer
   `refusé` (même convention que [[lancer-recherche-fp]]).
4. Anti-bot : pagination modérée, ne pas enchaîner plus de 5 pages sans pause.
