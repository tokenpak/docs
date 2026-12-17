"""Check both filesystem behaviors without assuming a particular host OS."""

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

from redirect_guard import on_post_build


class RedirectGuardTests(TestCase):
    def test_preserves_canonical_html_and_unrelated_redirects(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for directory_urls in (True, False):
                for same_file in (True, False):
                    with self.subTest(directory_urls=directory_urls, same_file=same_file):
                        mapping = {"quickstart.md": "QUICKSTART.md", "cli.md": "cli-reference.md"}
                        plugin = SimpleNamespace(redirects=mapping)
                        config = SimpleNamespace(
                            plugins={"redirects": plugin}, site_dir=tmp,
                            use_directory_urls=directory_urls,
                        )
                        for name in ("quickstart", "QUICKSTART"):
                            path = folder / (name + ("/index.html" if directory_urls else ".html"))
                            path.parent.mkdir(exist_ok=True)
                            path.write_text("content", encoding="utf-8")
                        with patch.object(Path, "samefile", return_value=same_file):
                            on_post_build(config)
                        self.assertEqual("quickstart.md" in plugin.redirects, not same_file)
                        self.assertIn("cli.md", plugin.redirects)
                        self.assertIn("quickstart.md", mapping)
