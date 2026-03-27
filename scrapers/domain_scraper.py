import requests
from bs4 import BeautifulSoup


def normalize_url(domain: str) -> str:
    domain = domain.strip()
    if domain.startswith("http://") or domain.startswith("https://"):
        return domain
    return f"https://{domain}"


def scrape_domain(domain: str) -> dict:
    url = normalize_url(domain)

    try:
        response = requests.get(url, timeout=20, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
        })
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")
