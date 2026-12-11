"""Reload the build dataset after a failed documentation render."""

from types import SimpleNamespace

from mkdocs_macros_sparqld import define_env

from catalog_fixtures import CatalogFixture

ASK_CAPTURE = "ASK { <urn:capture> <urn:status> <urn:saved> }"


def _environment(root):
    return SimpleNamespace(
        project_dir=root,
        conf={"docs_dir": str(root)},
        macro=lambda function: function,
        filter=lambda function: function,
    )


class BuildRecoveryTests(CatalogFixture):
    def test_failed_build_reloads_dataset(self):
        first = _environment(self.root)
        define_env(first)
        assert not bool(first.sparqld.query(ASK_CAPTURE))
        (self.root / "capture.ttl").write_text(
            "<urn:capture> <urn:status> <urn:saved> .\n"
        )
        assert not bool(first.sparqld.query(ASK_CAPTURE))
        retry = _environment(self.root)
        define_env(retry)
        assert bool(retry.sparqld.query(ASK_CAPTURE))
