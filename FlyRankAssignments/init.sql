CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL, 
    done BOOLEAN NOT NULL DEFAULT FALSE

);

INSERT INTO tasks (title , done)
SELECT 'make the health endpoints', TRUE
WHERE NOT EXISTS (SELECT 1 FROM tasks);
