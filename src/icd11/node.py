from dataclasses import dataclass
from typing import Self

from .uri import Scope, parse_uri


@dataclass(slots=True)
class Node:
    entity_key: str
    scope: Scope
    title: str

    fully_specified_name: str | None = None
    definition: str | None = None
    long_definition: str | None = None

    code: str | None = None
    class_kind: str | None = None
    block_id: str | None = None
    code_range: str | None = None

    @classmethod
    def from_entity(cls, entity: dict) -> Self:
        key, scope = parse_uri(entity["@id"])

        if source := entity.get("source"):
            source_key, source_scope = parse_uri(source)

            if source_scope != Scope.FOUNDATION or source_key != key:
                raise ValueError(f"Inconsistent source: {source}")

        return cls(
            entity_key=key,
            scope=scope,
            title=entity["title"]["@value"],
            fully_specified_name=entity.get("fullySpecifiedName", {}).get("@value"),
            definition=entity.get("definition", {}).get("@value"),
            long_definition=entity.get("longDefinition", {}).get("@value"),
            code=entity.get("code"),
            class_kind=entity.get("classKind"),
            block_id=entity.get("blockId"),
            code_range=entity.get("codeRange"),
        )
