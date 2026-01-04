from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from api.deps import get_db
from api import quries

app = FastAPI(title="YC Companies Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/companies")
def list_companies(
    page: int = 1,
    limit: int = 20,
    active: bool | None = None,
    search: str | None = None,
    db: Session = Depends(get_db)
):
    offset = (page - 1) * limit
    search_term = search if search else None

    rows = db.execute(
        quries.GET_COMPANIES,
        {
            "limit": limit,
            "offset": offset,
            "active": active,
            "search": search_term,
        },
    ).mappings().all()

    return {
        "page": page,
        "limit": limit,
        "data": rows,
    }

@app.get("/api/companies/{id}")
def company_detail(id: int, db: Session = Depends(get_db)):
    company = db.execute(
        quries.GET_COMPANY, {"id": id}
    ).mappings().first()

    if not company:
        return {"error": "Company not found"}

    snapshots = db.execute(
        quries.GET_SNAPSHOTS, {"id": id}
    ).mappings().all()

    enrichment = db.execute(
        quries.GET_ENRICHMENT, {"id": id}
    ).mappings().first()

    return {
        "company": company,
        "snapshots": snapshots,
        "enrichment": enrichment,
    }

@app.get("/api/analytics")
def analytics(db: Session = Depends(get_db)):
    return {
        "batches": db.execute(quries.GET_BATCH_ANALYTICS).mappings().all(),
        "stages": db.execute(quries.GET_STAGE_ANALYTICS).mappings().all(),
        "locations": db.execute(quries.GET_LOCATION_ANALYTICS).mappings().all(),
        "tags": db.execute(quries.GET_TAG_ANALYTICS).mappings().all(),
    }

@app.get("/api/scrape-runs")
def scrape_runs(db: Session = Depends(get_db)):
    return db.execute(
        quries.GET_SCRAPE_RUNS
    ).mappings().all()
