from dataclasses import dataclass
from enum import IntEnum
from typing import Self

from .node import Scope
from .uri import parse_uri


class Relation(IntEnum):
    FOUNDATION_CHILD = 1
    MMS_CHILD = 2


@dataclass(slots=True, frozen=True)
class Edge:
    source: str
    target: str
    relation: Relation

    @classmethod
    def from_entity(cls, entity: dict) -> list[Self]:
        source, scope = parse_uri(entity["@id"])

        relation = (
            Relation.FOUNDATION_CHILD
            if scope == Scope.FOUNDATION
            else Relation.MMS_CHILD
        )

        return [
            cls(
                source=source,
                target=parse_uri(child)[0],
                relation=relation,
            )
            for child in entity.get("child", [])
        ]
