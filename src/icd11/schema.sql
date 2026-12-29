CREATE TABLE IF NOT EXISTS nodes (
    id                      INTEGER PRIMARY KEY,
    entity_key              TEXT NOT NULL UNIQUE,
    source                  INTEGER NOT NULL,

    title                   TEXT NOT NULL,
    fully_specified_name    TEXT,
    definition              TEXT,
    long_definition         TEXT,

    code                    TEXT,
    class_kind              TEXT,
    block_id                TEXT,
    code_range              TEXT

    CHECK (source_mask IN (1, 2, 3))
);