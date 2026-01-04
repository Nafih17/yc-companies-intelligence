CREATE TABLE companies (
    id SERIAL PRIMARY KEY,
    yc_company_id TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    domain TEXT,
    first_seen_at TIMESTAMP DEFAULT NOW(),
    last_seen_at TIMESTAMP DEFAULT NOW(),
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE company_snapshots (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id) ON DELETE CASCADE,
    batch TEXT,
    stage TEXT,
    description TEXT,
    location TEXT,
    tags TEXT[],
    employee_range TEXT,
    scraped_at TIMESTAMP DEFAULT NOW(),
    data_hash TEXT,
    UNIQUE(company_id, data_hash)
);

CREATE TABLE company_web_enrichment (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id) ON DELETE CASCADE,
    has_careers_page BOOLEAN,
    has_blog BOOLEAN,
    contact_email TEXT,
    scraped_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE scrape_runs (
    id SERIAL PRIMARY KEY,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    total_companies INTEGER,
    new_companies INTEGER,
    updated_companies INTEGER,
    unchanged_companies INTEGER,
    failed_companies INTEGER,
    avg_time_per_company_ms FLOAT
);
