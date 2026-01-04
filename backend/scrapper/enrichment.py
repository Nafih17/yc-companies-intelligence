import requests
import re
from urllib.parse import urljoin

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")

def enrich_website(domain: str):
    if not domain:
        return None

    base_url = f"https://{domain}"

    result = {
        "has_careers_page": False,
        "has_blog": False,
        "contact_email": None
    }

    try:
        
        for path in ["/careers", "/jobs"]:
            url = urljoin(base_url, path)
            r = requests.get(url, timeout=3)
            if r.status_code == 200:
                result["has_careers_page"] = True
                break

        
        blog_url = urljoin(base_url, "/blog")
        r = requests.get(blog_url, timeout=3)
        if r.status_code == 200:
            result["has_blog"] = True

        
        r = requests.get(base_url, timeout=3)
        emails = EMAIL_REGEX.findall(r.text)
        if emails:
            result["contact_email"] = emails[0]

    except Exception:
        return None

    return result