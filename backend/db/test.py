import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from session import sessionlocal
from scrapper.utilis import generate_hash
from scrapper.yc_scrapper import fetch_all_companies

if __name__ == "__main__":
    companies = fetch_all_companies()
    print(f"Total comapnies fetched : {len(companies)}")
    sample = companies[0]
    print("sample data : ")
    for key, values in sample.items():
        print(f"{key} :{values}")
