import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hygiene import Config, find_failures, load_config, scan_text


def path(*parts: str) -> str:
    """Join path parts without embedding a local path in the test source."""
    return "/".join(parts)


def phrase(*words: str) -> str:
    """Join words without embedding an environment phrase in the test source."""
    return " ".join(words)


class HygieneTests(unittest.TestCase):
    def test_detects_home_path_and_credential_without_echoing_secret(self):
        home = "/" + "home/alice/project"
        token = "ghp_" + "A" * 30
        text = f"see {home}\ntoken = {token}\n"
        failures = scan_text("notes.md", text, Config())

        kinds = [failure.kind for failure in failures]

        self.assertIn("local_path", kinds)
        self.assertIn("credential", kinds)

        rendered = "\n".join(failure.render() for failure in failures)

        self.assertNotIn("alice", rendered)
        self.assertNotIn(token, rendered)

    def test_deny_terms_are_case_insensitive_and_word_bounded(self):
        term = "Forbidden" + "Project"
        config = Config(deny_terms=(term,))
        failures = scan_text("doc.md", f"The {term.lower()} rule.\n", config)

        self.assertEqual(len(failures), 1)
        self.assertEqual(failures[0].kind, "deny")
        self.assertTrue(scan_text("doc.md", f"Not{term}ish\n", config) == [])

    def test_config_exclude_skips_matching_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            (root / "keep.md").write_text("clean text\n", encoding="utf-8")
            (root / "secret.md").write_text("/" + "home/alice/x\n", encoding="utf-8")
            (root / "hygiene.toml").write_text(
                '[rules]\nexclude = ["secret.md"]\n', encoding="utf-8"
            )

            config = load_config(root / "hygiene.toml")
            failures = find_failures(root, config)

            self.assertEqual(failures, [])

    def test_clean_repository_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)

            (root / "README.md").write_text("A shared rule.\n", encoding="utf-8")
            self.assertEqual(find_failures(root, Config()), [])

    def test_custom_pattern_is_reported_by_index(self):
        config = Config(patterns=(__import__("re").compile("secret-value"),))
        failures = scan_text("x.md", "a secret-value here\n", config)

        self.assertEqual(len(failures), 1)
        self.assertEqual(failures[0].kind, "custom")
        self.assertNotIn("secret-value", failures[0].render())

    def test_detects_developer_environment_details(self):
        cases = {
            "tilde_path": (path("~", "projects", "demo", "build.sh"), "local_path"),
            "home_env": (path("$HOME", "work", "game"), "local_path"),
            "braced_home_env": (path("${HOME}", "work", "game"), "local_path"),
            "windows_forward_slash": ("C:" + "/" + "Users/alice/project", "local_path"),
            "volume_path": (path("", "Volumes", "backup", "assets"), "local_path"),
            "mount_path": (path("", "mnt", "data", "output"), "local_path"),
            "media_path": (path("", "media", "alice", "disk"), "local_path"),
            "mac_temp": (
                path("", "var", "folders", "ab", "cd", "T", "file"),
                "local_path",
            ),
            "runtime_dir": (
                path("", "run", "user", "1000", "wayland-0"),
                "local_path",
            ),
            "my_machine": (phrase("Works", "on", "my", "machine"), "local_environment"),
            "this_host": (
                phrase("Reproduce", "on", "this", "host"),
                "local_environment",
            ),
            "my_harness": (
                phrase("Run", "with", "my", "local", "test", "harness"),
                "local_environment",
            ),
            "my_compositor": (
                phrase("Open", "in", "my", "compositor"),
                "local_environment",
            ),
            "gpu_measurement": (
                phrase("Measured", "on", "an", "RTX", "4090"),
                "local_environment",
            ),
            "display_measurement": (
                phrase("Tested", "on", "Wayland"),
                "local_environment",
            ),
        }

        for name, (text, kind) in cases.items():
            with self.subTest(name=name):
                failures = scan_text("notes.md", text + "\n", Config())

                self.assertTrue(failures)
                self.assertIn(kind, {failure.kind for failure in failures})

    def test_portable_content_is_not_flagged(self):
        text = "\n".join(
            [
                "Run tools/check.sh from the repository root.",
                "Use " + path("$HOME", ".local", "bin") + " on CI runners.",
                "Config lives in " + path("~", ".config", "app") + " by default.",
                "Data lives in " + path("~", "Library", "Application Support", "app"),
                "The desktop session rule applies to every user.",
                "Document our environment variables in the README.",
                "The application supports Wayland and X11.",
                "Builds require an NVIDIA GPU.",
                "Tested on Intel x86_64 in CI.",
                "Use /usr/bin/env sh and localhost:8080.",
            ]
        )
        failures = scan_text("README.md", text + "\n", Config())

        self.assertEqual(failures, [])


if __name__ == "__main__":
    unittest.main()
