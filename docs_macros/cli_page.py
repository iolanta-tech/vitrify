"""Render CLI reference tables from the sparqld model."""

import re
from dataclasses import dataclass

from pyoxigraph import QuerySolutions
from sparqld import Sparqld

from docs_macros.query_files import load_query


@dataclass
class CliMacros:
    """Render CLI references using the documentation dataset."""

    sparqld: Sparqld

    def cli_arguments(self, command):
        return argument_table(self._select("cli-arguments.rq", command))

    def cli_commands(self):
        return command_cards(self._select("cli-commands.rq"))

    def _select(self, name, command=None):
        query = load_query(name)
        if command is not None:
            if re.fullmatch(r"[a-z]+", command) is None:
                raise ValueError(f"Invalid CLI command: {command}")
            query = query.replace("COMMAND", command)
        solutions = self.sparqld.query(query)
        if not isinstance(solutions, QuerySolutions):
            raise ValueError(f"{name} must return rows")
        columns = [projection.value for projection in solutions.variables]
        return [
            {
                column: "" if term is None else term.value
                for column, term in zip(columns, row, strict=True)
            }
            for row in solutions
        ]


def argument_table(rows):
    lines = [
        "| Argument | Required | Description |",
        "| --- | :---: | --- |",
    ]
    lines.extend(_argument_row(row) for row in rows)
    return "\n".join(lines)


def command_cards(rows):
    return "\n\n".join(_card(row) for row in rows)


def _argument_row(row):
    escaped = r"\|"
    usage = " or ".join(
        f"`{part.replace('|', escaped)}`" for part in row["usage"].split(" or ")
    )
    description = row["description"].replace("|", escaped)
    required = {
        "true": ':material-star:{ title="Required" }',
        "false": ':material-star-outline:{ title="Optional" }',
    }[row["required"]]
    return f"| {usage} | {required} | {description} |"


def _card(row):
    name = row["name"]
    page = row["page"]
    icon = row["icon"]
    summary = row["summary"]
    return "\n".join(
        (
            f"-   :material-{icon}: **[{name}]({page})**",
            "",
            "    ---",
            "",
            f"    {summary} [:material-arrow-right:]({page})",
        )
    )
