"""Read a crate file media type from the sparqld dataset."""

from pyoxigraph import Literal, NamedNode, Quad, Store

from docs_macros.rendering import artifacts
from docs_macros.rendering.directories import DirectoryRenderer

CRATE = artifacts.ROOT_DIR / "docs/examples/basic-example/eu-capitals"
FILE_IRI = "sparqld:examples/basic-example/eu-capitals/results.csv"
GRAPH_IRI = "sparqld:examples/basic-example/eu-capitals/ro-crate-metadata.json"


def _dataset(media_type=None):
    store = Store()
    if media_type is not None:
        file_node = NamedNode(FILE_IRI)
        graph = NamedNode(GRAPH_IRI)
        rdf_type = NamedNode("http://www.w3.org/1999/02/22-rdf-syntax-ns#type")
        store.add(
            Quad(file_node, rdf_type, NamedNode("http://schema.org/MediaObject"), graph)
        )
        store.add(
            Quad(
                file_node,
                NamedNode("http://schema.org/encodingFormat"),
                Literal(media_type),
                graph,
            )
        )
    return store


class FileMediaTypeTests:
    def test_unindexed_file_media_type_is_empty(self):
        assert (
            artifacts.ArtifactMetadata(_dataset()).file_media_type(CRATE, "query.rq")
            == ""
        )

    def test_directory_with_unindexed_files_renders(self):
        metadata = artifacts.ArtifactMetadata(_dataset())
        preview = "\n".join(DirectoryRenderer(metadata)._tree_lines(CRATE))
        assert "[`query.rq`](#file-queryrq)" in preview
        assert "[`results.csv`](#file-resultscsv)" in preview

    def test_metadata_file_is_json_ld(self):
        media_type = artifacts.ArtifactMetadata(_dataset()).file_media_type(
            CRATE, artifacts.METADATA
        )
        assert media_type == "application/ld+json"

    def test_result_media_type_comes_from_sparqld(self):
        media_type = artifacts.ArtifactMetadata(_dataset("text/csv")).file_media_type(
            CRATE, "results.csv"
        )
        assert media_type == "text/csv"
