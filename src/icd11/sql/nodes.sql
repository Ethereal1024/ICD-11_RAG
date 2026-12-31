-- name: get_node
SELECT
    *
FROM
    nodes
WHERE
    id = :id;

-- name: get_node_by_key
SELECT
    *
FROM
    nodes
WHERE
    entity_key = :entity_key;

-- name: get_node_id
SELECT
    id
FROM
    nodes
WHERE
    entity_key = :entity_key;

-- name: get_node_ids
SELECT
    entity_key,
    id
FROM
    nodes;

-- name: delete_node
DELETE FROM nodes
WHERE
    id = :id;

-- name: count_nodes
SELECT
    COUNT(*)
FROM
    nodes;

-- name: upsert_node
INSERT INTO
    nodes (
        entity_key,
        scope,
        title,
        fully_specified_name,
        definition,
        long_definition,
        code,
        class_kind,
        block_id,
        code_range
    )
VALUES
    (
        :entity_key,
        :scope,
        :title,
        :fully_specified_name,
        :definition,
        :long_definition,
        :code,
        :class_kind,
        :block_id,
        :code_range
    ) ON CONFLICT (entity_key) DO
UPDATE
SET
    scope = nodes.scope | excluded.scope,
    fully_specified_name = COALESCE(
        excluded.fully_specified_name,
        nodes.fully_specified_name
    ),
    definition = COALESCE(excluded.definition, nodes.definition),
    long_definition = COALESCE(excluded.long_definition, nodes.long_definition),
    code = COALESCE(excluded.code, nodes.code),
    class_kind = COALESCE(excluded.class_kind, nodes.class_kind),
    block_id = COALESCE(excluded.block_id, nodes.block_id),
    code_range = COALESCE(excluded.code_range, nodes.code_range) RETURNING id;