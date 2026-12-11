"""Read a crate file media type from the sparqld dataset."""

from mkdocs_macros_sparqld.table import SelectBindings

from docs_macros.rendering import artifacts
from docs_macros.rendering.directories import _tree_lines
from fixture import RecordedCall

CRATE = artifacts.ROOT_DIR / "docs/examples/basic-example/eu-capitals"
FILE_IRI = "sparqld:examples/basic-example/eu-capitals/results.csv"


def _query(rows):
    return RecordedCall(SelectBindings(columns=["format"], rows=rows))


class FileMediaTypeTests:
    def test_unindexed_file_media_type_is_empty(self):
        assert artifacts.file_media_type(_query([]), CRATE, "query.rq") == ""

    def test_directory_with_unindexed_files_renders(self):
        preview = "\n".join(_tree_lines(_query([]), CRATE))
        assert "[`query.rq`](#file-queryrq)" in preview
        assert "[`results.csv`](#file-resultscsv)" in preview

    def test_metadata_file_is_json_ld(self):
        media_type = artifacts.file_media_type(_query([]), CRATE, artifacts.METADATA)
        assert media_type == "application/ld+json"

    def test_result_media_type_comes_from_sparqld(self):
        query = _query([{"format": "text/csv"}])
        media_type = artifacts.file_media_type(query, CRATE, "results.csv")
        asked = query.arguments[0]
        assert media_type == "text/csv"
        assert FILE_IRI in asked
        assert "schema:MediaObject" in asked
        assert "schema:encodingFormat" in asked
