from sqlalchemy import text

GET_COMPANIES = text("""
SELECT
    id,
    yc_company_id,
    name,
    domain,
    is_active,
    last_seen_at
FROM companies
WHERE (:active IS NULL OR is_active = :active)
AND (
    :search IS NULL
    OR name ILIKE '%' || :search || '%'
    OR domain ILIKE '%' || :search || '%'
)
ORDER BY last_seen_at DESC
LIMIT :limit OFFSET :offset
""")

GET_COMPANY = text("""
SELECT
    id,
    yc_company_id,
    name,
    domain,
    first_seen_at,
    last_seen_at,
    is_active
FROM companies
WHERE id = :id
""")

GET_SNAPSHOTS = text("""
SELECT
    batch,
    stage,
    description,
    location,
    tags,
    employee_range,
    scraped_at
FROM company_snapshots
WHERE company_id = :id
ORDER BY scraped_at ASC
""")

GET_ENRICHMENT = text("""
SELECT
    has_careers_page,
    has_blog,
    contact_email,
    scraped_at
FROM company_web_enrichment
WHERE company_id = :id
ORDER BY scraped_at DESC
LIMIT 1
""")

GET_BATCH_ANALYTICS = text("""
SELECT
    batch,
    COUNT(*) AS count
FROM company_snapshots
GROUP BY batch
ORDER BY count DESC
""")

GET_STAGE_ANALYTICS = text("""
SELECT
    stage,
    COUNT(*) AS count
FROM company_snapshots
GROUP BY stage
ORDER BY count DESC
""")

GET_LOCATION_ANALYTICS = text("""
SELECT
    location,
    COUNT(*) AS count
FROM company_snapshots
WHERE location IS NOT NULL
GROUP BY location
ORDER BY count DESC
LIMIT 10
""")

GET_TAG_ANALYTICS = text("""
SELECT
    tag,
    COUNT(*) AS count
FROM (
    SELECT unnest(tags) AS tag
    FROM company_snapshots
) t
GROUP BY tag
ORDER BY count DESC
LIMIT 10
""")

GET_SCRAPE_RUNS = text("""
SELECT
    started_at,
    ended_at,
    total_companies,
    new_companies,
    updated_companies,
    unchanged_companies,
    failed_companies,
    avg_time_per_company_ms
FROM scrape_runs
ORDER BY started_at DESC
""")
