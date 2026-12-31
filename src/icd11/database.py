import sqlite3
from collections.abc import Iterable
from dataclasses import asdict
from pathlib import Path
from typing import Self

from .edge import Edge
from .node import Node
from .sql_loader import load_sql_files
from .uri import Scope

SQL_DIR = Path(__file__).parent / "sql"


class ICDDatabase:
    def __init__(self, path: str | Path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        self._sql = load_sql_files(SQL_DIR / "nodes.sql", SQL_DIR / "edges.sql")

        self._conn = sqlite3.connect(path)
        self._conn.row_factory = sqlite3.Row
        self._initialize()

    def _initialize(self) -> None:
        schema = SQL_DIR / "schema.sql"
        self._conn.executescript(schema.read_text(encoding="utf-8"))

    @staticmethod
    def _row_to_node(row: sqlite3.Row) -> Node:
        data = dict(row)
        data.pop("id")
        data["scope"] = Scope(data["scope"])
        return Node(**data)

    def upsert_node(self, node: Node) -> int:
        cursor = self._conn.execute(self._sql["upsert_node"], asdict(node))
        return cursor.fetchone()["id"]

    def get_node(self, node_id: int) -> Node | None:
        row = self._conn.execute(
            self._sql["get_node"],
            {"id": node_id},
        ).fetchone()

        return self._row_to_node(row) if row is not None else None

    def get_node_by_key(self, key: str) -> Node | None:
        row = self._conn.execute(
            self._sql["get_node_by_key"], {"entity_key": key}
        ).fetchone()
        return self._row_to_node(row) if row is not None else None

    def get_node_id(self, key: str) -> int | None:
        row = self._conn.execute(
            self._sql["get_node_id"], {"entity_key": key}
        ).fetchone()
        return row["id"] if row is not None else None

    def get_node_ids(self) -> dict[str, int]:
        cursor = self._conn.execute(self._sql["get_node_ids"])
        return dict(cursor)

    def insert_edges(self, edges: Iterable[Edge]) -> None:
        node_ids = self.get_node_ids()
        self._conn.executemany(
            self._sql["insert_edge"],
            (
                {
                    "source_id": node_ids[edge.source],
                    "target_id": node_ids[edge.target],
                    "relation": edge.relation,
                }
                for edge in edges
            ),
        )

    def delete_node(self, node_id: int) -> bool:
        cursor = self._conn.execute(self._sql["delete_node"], {"id": node_id})
        return cursor.rowcount > 0

    def count_nodes(self) -> int:
        return self._conn.execute(self._sql["count_nodes"]).fetchone()[0]

    def transection(self) -> sqlite3.Connection:
        return self._conn

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()
