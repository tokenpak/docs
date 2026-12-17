"""Keep a case-only redirect from overwriting its own destination."""

from pathlib import Path

from mkdocs.plugins import event_priority
from mkdocs.structure.files import File


@event_priority(100)
def on_post_build(config, **kwargs):
    """Run after rendering and before mkdocs-redirects writes its HTML."""
    plugin = config.plugins["redirects"]
    redirects = dict(plugin.redirects)
    for source, target in plugin.redirects.items():
        destination = target.split("#", 1)[0]
        if source.casefold() != destination.casefold():
            continue

        def output(name):
            page = File(name, "", config.site_dir, config.use_directory_urls)
            return Path(page.abs_dest_path)

        src, dst = output(source), output(destination)
        if dst.is_file() and src.is_file() and src.samefile(dst):
            del redirects[source]
    # Keep the configured map intact for the next incremental build.
    plugin.redirects = redirects
