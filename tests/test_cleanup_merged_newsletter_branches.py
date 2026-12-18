import subprocess
import unittest
from unittest.mock import patch

from scripts.cleanup_merged_newsletter_branches import (
    CleanupCandidate,
    MissingContent,
    branch_is_safe_to_delete,
    discover_candidates,
    flatten_pages,
    run_gh_api,
)


class CleanupMergedNewsletterBranchesTests(unittest.TestCase):
    def test_flattens_paginated_api_results(self):
        self.assertEqual(flatten_pages([[{"name": "a"}], [{"name": "b"}]]), [{"name": "a"}, {"name": "b"}])

    @patch("scripts.cleanup_merged_newsletter_branches.subprocess.run")
    def test_decodes_multiple_pages_without_gh_slurp(self, run):
        run.return_value.returncode = 0
        run.return_value.stdout = '[{"name":"a"}]\n[{"name":"b"}]\n'
        run.return_value.stderr = ""

        self.assertEqual(
            run_gh_api("repos/example/project/branches?per_page=100", paginate=True),
            [[{"name": "a"}], [{"name": "b"}]],
        )
        self.assertNotIn("--slurp", run.call_args.args[0])

    @patch("scripts.cleanup_merged_newsletter_branches.published_newsletter_files")
    @patch("scripts.cleanup_merged_newsletter_branches.branch_is_safe_to_delete", return_value=True)
    @patch("scripts.cleanup_merged_newsletter_branches.find_merged_upstream_pr")
    @patch("scripts.cleanup_merged_newsletter_branches.list_branches")
    def test_fork_cleanup_requires_a_merged_pr_and_published_file(self, branches, merged_pr, safe, files):
        branches.return_value = [
            "master",
            "Newsletter-421-translate-in-French",
            "Newsletter-422-translate-in-French",
        ]
        merged_pr.side_effect = [{"number": 2873, "head": {"sha": "abc"}}, None]
        files.return_value = ("_posts/fr/newsletters/2026-09-05-newsletter.md",)

        candidates, retained = discover_candidates(
            "Copinmalin/bitcoinops.github.io",
            "fork",
            "bitcoinops/bitcoinops.github.io",
            "Copinmalin",
        )

        self.assertEqual(
            candidates,
            [
                CleanupCandidate(
                    "Newsletter-421-translate-in-French",
                    "421",
                    2873,
                    ("_posts/fr/newsletters/2026-09-05-newsletter.md",),
                )
            ],
        )
        self.assertEqual([item.branch for item in retained], ["Newsletter-422-translate-in-French"])

    @patch("scripts.cleanup_merged_newsletter_branches.published_newsletter_files")
    @patch("scripts.cleanup_merged_newsletter_branches.branch_is_safe_to_delete", return_value=True)
    @patch("scripts.cleanup_merged_newsletter_branches.find_merged_upstream_pr")
    @patch("scripts.cleanup_merged_newsletter_branches.list_branches")
    def test_review_cleanup_ignores_unrelated_branches(self, branches, merged_pr, safe, files):
        branches.return_value = [
            "main",
            "feat/weekly-newsletter-review",
            "review/newsletter-420-33242811788",
        ]
        merged_pr.return_value = {"number": 2864}
        files.return_value = ("_posts/fr/newsletters/2026-08-28-newsletter.md",)

        candidates, retained = discover_candidates(
            "Copinmalin/translate-optech-news",
            "review",
            "bitcoinops/bitcoinops.github.io",
            "Copinmalin",
        )

        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].branch, "review/newsletter-420-33242811788")
        self.assertEqual(retained, [])

    @patch("scripts.cleanup_merged_newsletter_branches.published_newsletter_files")
    @patch("scripts.cleanup_merged_newsletter_branches.branch_is_safe_to_delete", return_value=True)
    @patch("scripts.cleanup_merged_newsletter_branches.find_merged_upstream_pr")
    @patch("scripts.cleanup_merged_newsletter_branches.list_branches")
    def test_monthly_review_and_fork_branches_are_supported(self, branches, merged_pr, safe, files):
        branches.return_value = ["Newsletters-2022-07-translate-in-French"]
        merged_pr.return_value = {"number": 3000, "head": {"sha": "abc"}}
        files.return_value = (
            "_posts/fr/newsletters/2022-07-06-newsletter.md",
            "_posts/fr/newsletters/2022-07-13-newsletter.md",
        )

        candidates, retained = discover_candidates(
            "Copinmalin/bitcoinops.github.io",
            "fork",
            "bitcoinops/bitcoinops.github.io",
            "Copinmalin",
        )

        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].newsletter_key, "2022-07")
        self.assertEqual(retained, [])
        merged_pr.assert_called_once_with(
            "bitcoinops/bitcoinops.github.io",
            "Copinmalin",
            "Newsletters-2022-07-translate-in-French",
        )

    @patch("scripts.cleanup_merged_newsletter_branches.published_newsletter_files")
    @patch("scripts.cleanup_merged_newsletter_branches.branch_is_safe_to_delete", return_value=True)
    @patch("scripts.cleanup_merged_newsletter_branches.find_merged_upstream_pr")
    @patch("scripts.cleanup_merged_newsletter_branches.list_branches")
    def test_missing_master_file_retains_branch(self, branches, merged_pr, safe, files):
        branches.return_value = ["review/newsletter-421-33917758394"]
        merged_pr.return_value = {"number": 2873}
        files.return_value = ()

        candidates, retained = discover_candidates(
            "Copinmalin/translate-optech-news",
            "review",
            "bitcoinops/bitcoinops.github.io",
            "Copinmalin",
        )

        self.assertEqual(candidates, [])
        self.assertEqual([item.branch for item in retained], ["review/newsletter-421-33917758394"])

    @patch("scripts.cleanup_merged_newsletter_branches.run_gh_api")
    def test_fork_branch_must_still_match_merged_pr_head(self, api):
        api.return_value = {"object": {"sha": "current"}}

        self.assertFalse(
            branch_is_safe_to_delete(
                "Copinmalin/bitcoinops.github.io",
                "fork",
                "Newsletter-421-translate-in-French",
                "bitcoinops/bitcoinops.github.io",
                {"head": {"sha": "merged-head"}},
                ("_posts/fr/newsletters/2026-09-04-newsletter.md",),
            )
        )

    @patch("scripts.cleanup_merged_newsletter_branches.run_gh_api")
    def test_review_branch_file_must_match_published_master_file(self, api):
        api.side_effect = [{"sha": "same-blob"}, {"sha": "same-blob"}]

        self.assertTrue(
            branch_is_safe_to_delete(
                "Copinmalin/translate-optech-news",
                "review",
                "review/newsletter-421-33917758394",
                "bitcoinops/bitcoinops.github.io",
                {"head": {"sha": "unused"}},
                ("_posts/fr/newsletters/2026-09-04-newsletter.md",),
            )
        )

    @patch("scripts.cleanup_merged_newsletter_branches.run_gh_api")
    def test_monthly_review_files_must_match_published_master_files(self, api):
        api.side_effect = [
            {"sha": "first"},
            {"sha": "first"},
            {"sha": "second"},
            {"sha": "second"},
        ]

        self.assertTrue(
            branch_is_safe_to_delete(
                "Copinmalin/translate-optech-news",
                "review",
                "review/month-2022-07-1234",
                "bitcoinops/bitcoinops.github.io",
                {"head": {"sha": "unused"}},
                (
                    "_posts/fr/newsletters/2022-07-06-newsletter.md",
                    "_posts/fr/newsletters/2022-07-13-newsletter.md",
                ),
            )
        )
        self.assertIn("review/months/2022-07/2022-07-06-newsletter.md", " ".join(call.args[0] for call in api.call_args_list))


    @patch("scripts.cleanup_merged_newsletter_branches.subprocess.run")
    def test_only_content_get_404_is_recoverable(self, run):
        for status, method, path in [
            (404, "GET", "contents/file"), (404, "GET", "branches"),
            (404, "DELETE", "git/refs/heads/test"), (401, "GET", "contents/file"),
            (403, "GET", "contents/file"), (429, "GET", "contents/file"),
            (503, "GET", "contents/file"),
        ]:
            with self.subTest(status=status, path=path):
                run.return_value = subprocess.CompletedProcess([], 1, "", f"gh: error (HTTP {status})")
                with self.assertRaises(RuntimeError) as error:
                    run_gh_api("repos/a/b/" + path, method=method)
                self.assertEqual(isinstance(error.exception, MissingContent),
                                 status == 404 and path == "contents/file")

    @patch("scripts.cleanup_merged_newsletter_branches.run_gh_api")
    def test_may_2019_and_missing_files_do_not_block_later_reviews(self, api):
        may = "review/month-2019-05-41519563482"
        names = [may] + [f"review/newsletter-{n}-123" for n in range(430, 434)]
        pr = [{"number": 2985, "merged_at": "2026-12-14"}]
        files = [{"filename": "_posts/fr/newsletters/2019-05-07-newsletter.md"}]
        march = {"filename": "_posts/fr/newsletters/2019-03-19-newsletter.md"}
        blob = {"sha": "same"}
        api.side_effect = [
            [{"name": name} for name in names],
            pr, files + [march],
            pr, files, MissingContent("master"),
            pr, files, blob, MissingContent("review"),
            pr, files, blob, {"sha": "different"},
            pr, files, blob, blob,
        ]
        candidates, retained = discover_candidates("a/b", "review", "c/d", "a")
        self.assertEqual([item.branch for item in candidates], names[-1:])
        self.assertEqual([item.branch for item in retained], names[:-1])
        for item, reason in zip(retained, ["2019-03-19", "master", "review", "différent"]):
            self.assertTrue(item.warning)
            self.assertIn(reason, item.reason)

    @patch("scripts.cleanup_merged_newsletter_branches.run_gh_api")
    def test_fork_with_matching_head_requires_publication(self, api):
        api.side_effect = [{"object": {"sha": "abc"}}, MissingContent("master")]
        with self.assertRaises(MissingContent):
            branch_is_safe_to_delete(
                "a/b", "fork", "Newsletter-421-translate-in-French", "c/d",
                {"head": {"sha": "abc"}}, ("_posts/fr/newsletters/2026-09-04-newsletter.md",),
            )


if __name__ == "__main__":
    unittest.main()
