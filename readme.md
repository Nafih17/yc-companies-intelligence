YC Companies Intelligence Platform
Overview

YC Companies Intelligence Platform is a production-grade data pipeline and analytics system that scrapes Y Combinator company data, tracks historical changes, enriches company websites, exposes analytics APIs, and visualizes insights through a Next.js frontend.

This project demonstrates end-to-end system design:
Scraper → Database → API → Frontend → Analytics.

Architecture
YC Website
   ↓
Python Scraper (Algolia API)
   ↓
PostgreSQL
   ├── companies
   ├── company_snapshots
   ├── company_web_enrichment
   └── scrape_runs
   ↓
FastAPI Backend
   ↓
Next.js Frontend
   ├── Company Explorer
   ├── Company Detail Page
   └── Analytics Dashboard

Tech Stack
Backend / Scraper

Python

requests

asyncio

hashlib (SHA256)

logging

SQLAlchemy

FastAPI

Database

PostgreSQL

Frontend

Next.js (React)

Axios

Charts

Recharts

Data Collected

For each YC company:

Company name

YC company ID

Website domain

YC batch

Company stage (Active / Acquired / Public)

Description

Location

Tags

Employee size range

Database Schema
companies
Field	Type
id	PK
yc_company_id	Unique
name	Text
domain	Text
first_seen_at	Timestamp
last_seen_at	Timestamp
is_active	Boolean
company_snapshots
Field	Type
id	PK
company_id	FK
batch	Text
stage	Text
description	Text
location	Text
tags	JSON / Array
employee_range	Text
scraped_at	Timestamp
data_hash	SHA256

Rule: Snapshot inserted only if data_hash changes.

company_web_enrichment
Field	Type
company_id	FK
has_careers_page	Boolean
has_blog	Boolean
contact_email	Text
scraped_at	Timestamp
scrape_runs
Field	Type
id	PK
started_at	Timestamp
ended_at	Timestamp
total_companies	Integer
new_companies	Integer
updated_companies	Integer
unchanged_companies	Integer
failed_companies	Integer
avg_time_per_company_ms	Float
Incremental Scraping Logic

YC companies fetched via Algolia pagination

Each company normalized and hashed

Companies table upserted using yc_company_id

Snapshots inserted only when data_hash changes

Companies missing from latest run marked is_active = false

Scrape failures logged without stopping execution

Each run recorded in scrape_runs

Website Enrichment

For each company website:

Detect /careers or /jobs

Detect /blog

Extract contact email via regex

Timeout: 3 seconds per site

Failures handled gracefully

Performance Measurement

Per scraper run:

Total companies processed

New / Updated / Unchanged / Failed counts

Total runtime recorded

Stored in scrape_runs

Logs saved to:

scraper.log

API Endpoints
GET /api/companies

Pagination

Search by name or domain

Filter by active/inactive

GET /api/companies/{id}

Company details

Snapshot history

Website enrichment data

GET /api/analytics

Companies per batch

Stage distribution

Top locations

Most common tags

GET /api/scrape-runs

Scraper execution history

Performance metrics

Frontend Pages
Company Explorer

Search

Pagination

Active status

Company listing

Company Detail Page

Company profile

Snapshot history

Stage changes

Enrichment info

Analytics Dashboard

Companies per batch (bar chart)

Stage distribution (pie chart)

Top locations (bar chart)

Tag frequency (bar chart)

Data Integrity Guarantees

No duplicate companies

No duplicate snapshots

Foreign key constraints enforced

Consistent tag and category naming

Graceful error handling

Live URLs

GitHub Repository: <https://github.com/Nafih17/yc-companies-intelligence>

Live Website: <https://yc-companies-intelligence.vercel.app/L>