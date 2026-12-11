CREATE TABLE IF NOT EXISTS atlas_records (
    id SERIAL PRIMARY KEY,
    ai_name VARCHAR(32) NOT NULL DEFAULT 'Atlas',
    version VARCHAR(16) NOT NULL DEFAULT 'v6.2.0',
    payload TEXT NOT NULL
);
