-- name: insert_edge
INSERT INTO
    edges (source_id, target_id, relation)
VALUES
    (:source_id, :target_id, :relation) ON CONFLICT (source_id, relation, target_id) DO NOTHING;