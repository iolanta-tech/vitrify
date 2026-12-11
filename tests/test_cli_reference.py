"""Render CLI pages from the generated model and authored hints."""

from pathlib import Path

from sparqld import Sparqld

from docs_macros.cli_page import CliMacros

DOCS = Path(__file__).resolve().parents[1] / "docs"


class CliReferenceTests:
    def test_sparql_arguments_come_from_the_model(self):
        table = _macros().cli_arguments("sparql")
        assert "SPARQL endpoint URL." in table
        assert ("`--query PATH` or `--query -`") in table
        assert "[RO-Crate](https://www.researchobject.org/ro-crate/)" in table
        assert "fallback filename extension." in table

    def test_context_arguments_come_from_the_model(self):
        table = _macros().cli_arguments("context")
        assert "Absolute HTTP(S) URL of the context." in table
        assert ("`--as jsonld` or `--as yamlld`") in table
        assert ':material-star:{ title="Required" }' in table
        assert ':material-star-outline:{ title="Optional" }' in table

    def test_command_cards_come_from_the_model(self):
        cards = _macros().cli_commands()
        assert "**[sparql](../sparql.md)**" in cards
        assert "**[context](../context/index.md)**" in cards
        assert cards.index("sparql") < cards.index("context")



def _macros():
    return CliMacros(Sparqld(config=DOCS.parent / "sparqld.toml", watch=False))
