from dataclasses import dataclass
from enum import IntFlag
from typing import Self
from urllib.parse import urlsplit


class SourceMask(IntFlag):
    FOUNDATION = 1
    MMS = 2


@dataclass(slots=True)
class Node:
    entity_key: str
    source: SourceMask
    title: str

    fully_specified_name: str | None = None
    definition: str | None = None
    long_definition: str | None = None

    code: str | None = None
    class_kind: str | None = None
    block_id: str | None = None
    code_range: str | None = None

    @classmethod
    def from_foundation(cls, entity: dict) -> Self:
        path = urlsplit(entity["@id"]).path
        key = path.removeprefix("/icd/entity").lstrip("/") or "foundation"

        return cls(
            entity_key=key,
            source=SourceMask.FOUNDATION,
            title=entity["title"]["@value"],
            fully_specified_name=entity.get("fullySpecifiedName", {}).get("@value"),
            definition=entity.get("definition", {}).get("@value"),
            long_definition=entity.get("longDefinition", {}).get("@value"),
        )
