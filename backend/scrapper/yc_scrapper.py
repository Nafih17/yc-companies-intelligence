import requests

ALGOLIA_URL = "https://45bwzj1sgc-dsn.algolia.net/1/indexes/*/queries?x-algolia-agent=Algolia%20for%20JavaScript%20(3.35.1)%3B%20Browser%3B%20JS%20Helper%20(3.16.1)&x-algolia-application-id=45BWZJ1SGC&x-algolia-api-key=MjBjYjRiMzY0NzdhZWY0NjExY2NhZjYxMGIxYjc2MTAwNWFkNTkwNTc4NjgxYjU0YzFhYTY2ZGQ5OGY5NDMxZnJlc3RyaWN0SW5kaWNlcz0lNUIlMjJZQ0NvbXBhbnlfcHJvZHVjdGlvbiUyMiUyQyUyMllDQ29tcGFueV9CeV9MYXVuY2hfRGF0ZV9wcm9kdWN0aW9uJTIyJTVEJnRhZ0ZpbHRlcnM9JTVCJTIyeWNkY19wdWJsaWMlMjIlNUQmYW5hbHl0aWNzVGFncz0lNUIlMjJ5Y2RjJTIyJTVE"

def fetch_all_companies():
    companies = []
    page = 0
    hits_per_page = 100

    while True:
        body = {
            "requests": [
                {
                    "indexName": "YCCompany_production",
                    "params": f"query=&hitsPerPage={hits_per_page}&page={page}"
                }
            ]
        }

        r = requests.post(ALGOLIA_URL, json=body, timeout=15)

        if r.status_code != 200:
            print("STATUS:", r.status_code)
            print("BODY:", r.text[:300])
            raise SystemExit("Algolia blocked this IP")

        hits = r.json()["results"][0]["hits"]
        if not hits:
            break

        companies.extend(hits)
        print(f"Page {page} → {len(hits)}")

        if len(hits) < hits_per_page:
            break
        page += 1

    return companies
