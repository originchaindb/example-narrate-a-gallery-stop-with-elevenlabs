-- Narrate a gallery stop with ElevenLabs
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.gallery (id TEXT PRIMARY KEY, position BIGINT, body TEXT, approved BIGINT);

INSERT INTO unishop.gallery VALUES ('Fossil', 2, 'Find the spiral', 1), ('Shell', 1, 'Look at the ridges', 1), ('Draft', 3, 'Future work', 0);

SELECT id, position, approved
FROM unishop.gallery
ORDER BY position;

SELECT id, body
FROM unishop.gallery
WHERE approved = 1
ORDER BY position;
