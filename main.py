import argparse
import json
from scrapers.domain_scraper import scrape_domain


def main():
    parser = argparse.ArgumentParser(description="Simple scraping backend")
    parser.add_argument("--domain", required=True, help="Domain to scrape, e.g. example.com")
    args = parser.parse_args()

    result = scrape_domain(args.domain)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
