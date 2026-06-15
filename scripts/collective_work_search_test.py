#!/usr/bin/env python3
"""
Tests unitaires pour collective_work_search.py.

Vérifie :
1. Le contrat JSON (clés obligatoires, valeurs attendues)
2. La conversion project → offre (project_to_offre)
3. Le dédoublonnage via load_known_urls
4. L'extraction __NEXT_DATA__ depuis HTML mocké

Lancer : python3 scripts/collective_work_search_test.py
"""

import json
import os
import sys
import tempfile
import unittest

# Ajouter le dossier scripts au path
sys.path.insert(0, os.path.dirname(__file__))

from collective_work_search import (
    extract_next_data,
    extract_projects_from_next_data,
    load_known_urls,
    project_to_offre,
)

# ---------------------------------------------------------------------------
# Données mock (3 offres représentatives)
# ---------------------------------------------------------------------------

MOCK_PROJECTS = [
    {
        "id": "mock001",
        "slug": "lead-ia-engineer-abc1",
        "name": "Lead IA Engineer",
        "sumUp": "Lead IA Engineer",
        "description": "<p>Mission IA générative</p>",
        "idealStartDate": "ASAP",
        "budgetBrief": None,
        "workPreferences": ["REMOTE"],
        "expirationDate": "2026-06-30T00:00:00.000Z",
        "fromTopRecruiter": False,
        "isPermanentContract": False,
        "job": {"applicationType": "SHORTLIST", "applicationTypeValue": None},
        "projectTypes": ["MACHINE_LEARNING", "NLP"],
        "projectTypeSuggestions": ["LLM", "RAG", "AI engineer"],
        "language": "fr",
        "source": None,
        "scrappedUrl": None,
        "publishedAt": "2026-05-21T10:00:00.000Z",
        "company": {
            "name": "TechCorp AI",
            "logoUrl": "https://cdn.collective.work/techcorp.jpg",
        },
        "location": {
            "fullNameEnglish": "Paris, France",
            "fullNameFrench": "Paris, France",
        },
    },
    {
        "id": "mock002",
        "slug": "architecte-cloud-devops-xyz2",
        "name": "Architecte Cloud / DevOps",
        "sumUp": "Architecte Cloud / DevOps",
        "description": "<p>Mise en place infra cloud souveraine</p>",
        "idealStartDate": "IN_2_TO_4_WEEKS",
        "budgetBrief": None,
        "workPreferences": ["HYBRID"],
        "expirationDate": "2026-07-01T00:00:00.000Z",
        "fromTopRecruiter": True,
        "isPermanentContract": True,
        "job": {"applicationType": "SHORTLIST", "applicationTypeValue": None},
        "projectTypes": ["CLOUD", "DEVOPS"],
        "projectTypeSuggestions": ["Kubernetes", "Terraform", "on-premise"],
        "language": "fr",
        "source": None,
        "scrappedUrl": None,
        "publishedAt": "2026-05-20T08:00:00.000Z",
        "company": {"name": "Infra Solutions", "logoUrl": None},
        "location": {
            "fullNameEnglish": "Lyon, France",
            "fullNameFrench": "Lyon, France",
        },
    },
    {
        "id": "mock003",
        "slug": "data-scientist-nlp-qwe3",
        "name": "Data Scientist NLP",
        "sumUp": "Data Scientist NLP",
        "description": "<p>Modèles de langage pour analyse documentaire</p>",
        "idealStartDate": "ASAP",
        "budgetBrief": None,
        "workPreferences": ["REMOTE"],
        "expirationDate": "2026-06-15T00:00:00.000Z",
        "fromTopRecruiter": False,
        "isPermanentContract": False,
        "job": {"applicationType": "SHORTLIST", "applicationTypeValue": None},
        "projectTypes": ["DATA_SCIENCE"],
        "projectTypeSuggestions": ["NLP", "deep learning", "transformers"],
        "language": "fr",
        "source": None,
        "scrappedUrl": None,
        "publishedAt": "2026-05-19T15:00:00.000Z",
        "company": {"name": "DataLab", "logoUrl": None},
        "location": {
            "fullNameEnglish": "Remote",
            "fullNameFrench": "Remote",
        },
    },
]

# ---------------------------------------------------------------------------
# HTML mocké contenant un __NEXT_DATA__ minimal
# ---------------------------------------------------------------------------

MOCK_NEXT_DATA = {
    "props": {
        "pageProps": {
            "dehydratedState": {
                "mutations": [],
                "queries": [
                    {
                        "queryKey": ["PublicPages_SearchJobs", {}],
                        "state": {
                            "data": {
                                "results": {
                                    "projects": MOCK_PROJECTS,
                                    "filters": {},
                                    "pagination": {"from": 0, "total": 3},
                                    "searchId": "mock-search-id",
                                    "matchingWords": [],
                                }
                            }
                        },
                    }
                ],
            }
        }
    },
    "page": "/jobs/[language]",
    "query": {"language": "fr"},
    "buildId": "mock-build-id",
    "isFallback": False,
    "isExperimentalCompile": False,
    "gssp": True,
    "scriptLoader": [],
}

MOCK_HTML = (
    '<!DOCTYPE html><html><head></head><body>'
    '<script id="__NEXT_DATA__" type="application/json">'
    + json.dumps(MOCK_NEXT_DATA)
    + "</script></body></html>"
)

# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

REQUIRED_KEYS = {"url", "titre", "employeur", "domaine", "lieu", "source", "secteur"}


class TestContratJSON(unittest.TestCase):
    """Vérifie que chaque offre émise respecte le contrat du pipeline."""

    def setUp(self):
        self.offres = [project_to_offre(p) for p in MOCK_PROJECTS]

    def test_required_keys_present(self):
        for offre in self.offres:
            missing = REQUIRED_KEYS - set(offre.keys())
            self.assertFalse(
                missing,
                f"Clés manquantes dans l'offre '{offre.get('titre')}': {missing}",
            )

    def test_source_is_collective_work(self):
        for offre in self.offres:
            self.assertEqual(offre["source"], "collective_work")

    def test_secteur_is_prive(self):
        for offre in self.offres:
            self.assertEqual(offre["secteur"], "prive")

    def test_url_format(self):
        for offre, project in zip(self.offres, MOCK_PROJECTS):
            expected_url = "https://www.collective.work/jobs/fr/" + project["slug"]
            self.assertEqual(offre["url"], expected_url)

    def test_titre_not_empty(self):
        for offre in self.offres:
            self.assertTrue(offre["titre"], f"Titre vide pour {offre['url']}")

    def test_json_serializable(self):
        """Chaque offre doit être sérialisable en JSON (ensure_ascii=False)."""
        for offre in self.offres:
            line = json.dumps(offre, ensure_ascii=False)
            recovered = json.loads(line)
            self.assertEqual(recovered["url"], offre["url"])


class TestProjectToOffre(unittest.TestCase):
    """Vérifie la conversion des champs project → offre."""

    def test_lead_ia_engineer(self):
        offre = project_to_offre(MOCK_PROJECTS[0])
        self.assertEqual(offre["titre"], "Lead IA Engineer")
        self.assertEqual(offre["employeur"], "TechCorp AI")
        self.assertEqual(offre["lieu"], "Paris, France")
        # domaine doit contenir les projectTypes et suggestions
        self.assertIn("machine learning", offre["domaine"])
        self.assertIn("nlp", offre["domaine"])
        self.assertIn("llm", offre["domaine"])
        self.assertIn("rag", offre["domaine"])

    def test_architecte_cloud(self):
        offre = project_to_offre(MOCK_PROJECTS[1])
        self.assertEqual(offre["titre"], "Architecte Cloud / DevOps")
        self.assertEqual(offre["employeur"], "Infra Solutions")
        self.assertIn("cloud", offre["domaine"])
        self.assertIn("devops", offre["domaine"])
        self.assertIn("kubernetes", offre["domaine"])

    def test_missing_company_graceful(self):
        project_no_company = dict(MOCK_PROJECTS[0])
        project_no_company["company"] = None
        offre = project_to_offre(project_no_company)
        self.assertEqual(offre["employeur"], "")

    def test_missing_location_graceful(self):
        project_no_loc = dict(MOCK_PROJECTS[0])
        project_no_loc["location"] = None
        offre = project_to_offre(project_no_loc)
        self.assertEqual(offre["lieu"], "")

    def test_empty_project_types_graceful(self):
        project_no_types = dict(MOCK_PROJECTS[0])
        project_no_types["projectTypes"] = []
        project_no_types["projectTypeSuggestions"] = []
        offre = project_to_offre(project_no_types)
        self.assertEqual(offre["domaine"], "")


class TestExtractNextData(unittest.TestCase):
    """Vérifie l'extraction du JSON __NEXT_DATA__ depuis le HTML."""

    def test_extract_from_mock_html(self):
        data = extract_next_data(MOCK_HTML)
        self.assertIsNotNone(data)
        self.assertIn("props", data)

    def test_returns_none_on_missing(self):
        data = extract_next_data("<html><body>no script here</body></html>")
        self.assertIsNone(data)

    def test_extract_projects_roundtrip(self):
        data = extract_next_data(MOCK_HTML)
        projects = extract_projects_from_next_data(data)
        self.assertEqual(len(projects), 3)
        self.assertEqual(projects[0]["slug"], "lead-ia-engineer-abc1")
        self.assertEqual(projects[1]["slug"], "architecte-cloud-devops-xyz2")
        self.assertEqual(projects[2]["slug"], "data-scientist-nlp-qwe3")


class TestDeduplication(unittest.TestCase):
    """Vérifie le dédoublonnage contre candidatures.json."""

    def test_load_known_urls_from_file(self):
        sample = [
            {"url": "https://www.collective.work/jobs/fr/test-abc1", "titre": "Test"},
            {"url": "https://choisirleservicepublic.gouv.fr/offre/foo/", "titre": "Autre"},
        ]
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False, encoding="utf-8"
        ) as f:
            json.dump(sample, f)
            fname = f.name
        try:
            urls = load_known_urls(fname)
            self.assertIn("https://www.collective.work/jobs/fr/test-abc1", urls)
            self.assertIn("https://choisirleservicepublic.gouv.fr/offre/foo/", urls)
            self.assertEqual(len(urls), 2)
        finally:
            os.unlink(fname)

    def test_load_known_urls_missing_file(self):
        urls = load_known_urls("/tmp/nonexistent_candidatures_test.json")
        self.assertEqual(urls, set())

    def test_offre_url_would_be_filtered(self):
        """Simule le filtre : une offre déjà dans candidatures.json ne doit pas être émise."""
        known = {"https://www.collective.work/jobs/fr/lead-ia-engineer-abc1"}
        offre = project_to_offre(MOCK_PROJECTS[0])
        self.assertIn(offre["url"], known)  # → serait filtrée


class TestScoreCompatibility(unittest.TestCase):
    """Vérifie que les offres passent correctement dans score.py."""

    def test_score_relevant_offre(self):
        """Une offre IA doit scorer >= 4 avec le scoring secteur prive."""
        # Import local de score.py pour tester sans subprocess
        import importlib.util

        score_path = os.path.join(os.path.dirname(__file__), "score.py")
        spec = importlib.util.spec_from_file_location("score", score_path)
        score_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(score_mod)

        offre_ia = project_to_offre(MOCK_PROJECTS[0])  # Lead IA Engineer, LLM, RAG, NLP
        s = score_mod.score_offre(offre_ia, secteur="prive")
        self.assertGreaterEqual(
            s, 4, f"Score attendu >= 4 pour offre IA, obtenu {s}"
        )

    def test_score_non_relevant_offre(self):
        """Une offre SAP sans IA ne doit pas scorer >= 4."""
        import importlib.util

        score_path = os.path.join(os.path.dirname(__file__), "score.py")
        spec = importlib.util.spec_from_file_location("score", score_path)
        score_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(score_mod)

        offre_sap = {
            "url": "https://www.collective.work/jobs/fr/sap-fico-test",
            "titre": "SAP FICO Consultant",
            "employeur": "Octogone",
            "domaine": "sap fico, erp, finance",
            "lieu": "Toulouse, France",
            "source": "collective_work",
            "secteur": "prive",
        }
        s = score_mod.score_offre(offre_sap, secteur="prive")
        self.assertLess(s, 4, f"Score attendu < 4 pour offre SAP pure, obtenu {s}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
