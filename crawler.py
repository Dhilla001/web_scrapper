from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import mechanicalsoup
import argparse

def crawl(url):
    requests.packages.urllib3.disable_warnings(
        requests.packages.urllib3.exceptions.InsecureRequestWarning
    )

    br = mechanicalsoup.Browser()
    urls = [url]
    visited = set([url])

    while len(urls) > 0:
        current_url = urls.pop(0)

        try:
            response = br.get(current_url, verify=False)
            response.encoding = 'utf-8'

            soup = BeautifulSoup(response.content, 'html.parser')

            for link in soup.find_all('a', href=True):
                newurl = urljoin(response.url, link['href'])

                if newurl.startswith(url) and newurl not in visited:
                    visited.add(newurl)
                    urls.append(newurl)
                    print(newurl)

        except Exception as e:
            print(f"Error crawling {current_url}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Web scraper with URL crawling.")
    parser.add_argument("-t", "--url", type=str, help="URL to start crawling", required=True)
    args = parser.parse_args()

    crawl(args.url)