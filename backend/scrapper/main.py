import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scrapper.yc_scrapper import fetch_all_companies
from scrapper.utilis import generate_hash
from db.session import sessionlocal
from datetime import datetime
from urllib.parse import urlparse
from sqlalchemy import text
from scrapper.enrichment import enrich_website

def extract_domain(url):
    if not url:
        return None
    return urlparse(url).netloc.replace("www.", "")

def normalize_company(raw):
    return {
        "yc_company_id" : str(raw.get("objectID")),
        "name" : raw.get("name"),
        "domain" : extract_domain(raw.get("website")),
        "batch" : raw.get("batch"),
        "stage" : raw.get("status"),
        "description" : raw.get("one_liner"),
        "location" : raw.get("location"),
        "tags" : raw.get("tags") or [],
        "employee_range" : raw.get("team_size")
    }

def main():
    db = sessionlocal()
    start_time = datetime.utcnow()
    companies = fetch_all_companies()
    new_count = 0
    updated_count = 0
    unchanged_count = 0
    failed_count = 0
    seen_ids = set()

    for row in companies:
        try:
            data = normalize_company(row)
            seen_ids.add(data["yc_company_id"])
            
            hash_input = (
                f"{data['batch']}{data['stage']}{data['description']}"
                f"{data['location']}{sorted(data['tags'])}{data['employee_range']}"
            )
            data_hash = generate_hash(hash_input)

            result = db.execute(text(
                """
                INSERT INTO companies (yc_company_id, name, domain, first_seen_at, last_seen_at, is_active)
                VALUES (:yc_company_id, :name, :domain, NOW(), NOW(), TRUE)
                ON CONFLICT (yc_company_id) DO UPDATE SET
                    name = EXCLUDED.name,
                    domain = EXCLUDED.domain,
                    last_seen_at = NOW(),
                    is_active = TRUE
                RETURNING id"""
            ), data)

            company_id = result.fetchone()[0]
            
            last_hash = db.execute(text(
                """
                SELECT data_hash FROM company_snapshots
                WHERE company_id = :cid
                ORDER BY scraped_at DESC 
                LIMIT 1
                """
            ), {"cid": company_id}).scalar()

            enrichment = enrich_website(data['domain'])
            print("enrichment : ", enrichment)
            if enrichment:
                db.execute(text(
                    """
                    INSERT INTO company_web_enrichment
                    (company_id, has_careers_page, has_blog, contact_email, scraped_at)
                    VALUES 
                    (:company_id, :careers, :blog, :email, NOW())"""
                ),
                {
                    "company_id":company_id,
                    "careers" : enrichment["has_careers_page"],
                    "blog" : enrichment["has_blog"],
                    "email" : enrichment['contact_email']
                })

            if last_hash ==  data_hash:
                unchanged_count += 1
                continue

            db.execute(text(
                """
                INSERT INTO company_snapshots(company_id, batch, stage, description, location, tags, employee_range, data_hash, scraped_at)
                VALUES (:company_id, :batch, :stage, :description, :location, :tags, :employee_range, :data_hash, NOW())
                """
            ), {
                **data,
                "company_id": company_id,
                "data_hash": data_hash
            })

            if last_hash is None:
                new_count += 1
            else:
                updated_count += 1

        except Exception as e:
            failed_count += 1
            print("Failed company:", row.get("name"), e)

    if seen_ids:
        db.execute(text(
            """
            UPDATE companies
            SET is_active = FALSE
            WHERE yc_company_id NOT IN :seen_ids
            """
        ), {"seen_ids": tuple(seen_ids)})
        
    db.commit()

    end_time = datetime.utcnow()
    total = new_count + updated_count + unchanged_count

    db.execute(text(
        """
        INSERT INTO scrape_runs
        (started_at, ended_at, total_companies, new_companies,
        updated_companies, unchanged_companies, failed_companies,
        avg_time_per_company_ms)
        VALUES
        (:start, :end, :total, :new, :updated, :unchanged, :failed, 0)"""
    ), {
        "start": start_time,
        "end": end_time,
        "total": total,
        "new": new_count,
        "updated": updated_count,
        "unchanged": unchanged_count,
        "failed": failed_count
    })
    db.commit()

    print("New:", new_count, "Updated:", updated_count, "Unchanged:", unchanged_count, "Failed:", failed_count)

if __name__ == "__main__":
    main()