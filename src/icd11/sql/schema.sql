PRAGMA foreign_keys = ON
CREATE TABLE IF NOT EXISTS
    nodes (
        id INTEGER PRIMARY KEY,
        entity_key TEXT NOT NULL UNIQUE,
        source INTEGER NOT NULL,
        title TEXT NOT NULL,
        fully_specified_name TEXT,
        definition TEXT,
        long_definition TEXT,
        code TEXT,
        class_kind TEXT,
        block_id TEXT,
        code_range TEXT CHECK (source_mask IN (1, 2, 3))
    );

CREATE TABLE IF NOT EXISTS
    edges (
        source_id INTEGER NOT NULL,
        target_id INTEGER NOT NULL,
        relation INTEGER NOT NULL,
        PRIMARY KEY (source_id, relation, target_id),
        FOREIGN KEY (source_id) REFERENCES nodes (id) ON DELETE CASCADE,
        FOREIGN KEY (target_id) REFERENCES nodes (id) ON DELETE CASCADE
    ) WITHOUT ROWID;

CREATE INDEX IF NOT EXISTS idx_edges_reverse ON edges (target_id, relation, source_id);