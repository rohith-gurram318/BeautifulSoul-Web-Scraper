import ipaddress
import socket
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser

USER_AGENT = "BeautifulSoulEducationalScraper/1.0 (learning project)"
TIMEOUT = 12
MAX_BYTES = 2_000_000

class ScrapeError(Exception):
    """Expected, user-friendly scraping error."""

def validate_public_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ScrapeError("Enter a valid public http:// or https:// URL.")
    host = parsed.hostname.lower()
    if host in ("localhost",) or host.endswith(".localhost"):
        raise ScrapeError("Localhost URLs are not supported.")
    try:
        addresses = socket.getaddrinfo(host, None)
        for item in addresses:
            ip = ipaddress.ip_address(item[4][0])
            if not ip.is_global:
                raise ScrapeError("Private or local network addresses are not allowed.")
    except socket.gaierror:
        raise ScrapeError("The website address could not be resolved.")
    return parsed

def robots_allows(url):
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    parser = RobotFileParser()
    parser.set_url(robots_url)
    try:
        response = requests.get(robots_url, headers={"User-Agent": USER_AGENT}, timeout=TIMEOUT)
        if response.status_code == 404:
            return True
        if response.status_code >= 400:
            return False
        parser.parse(response.text.splitlines())
        return parser.can_fetch(USER_AGENT, url)
    except requests.RequestException:
        return False

def scrape_page(url, css_selector="a", field="text"):
    validate_public_url(url)
    if not robots_allows(url):
        raise ScrapeError("Scraping is disallowed by robots.txt or its policy could not be checked.")
    try:
        response = requests.get(
            url, headers={"User-Agent": USER_AGENT},
            timeout=TIMEOUT, stream=True
        )
        response.raise_for_status()
        content_type = response.headers.get("Content-Type", "").lower()
        if "text/html" not in content_type:
            raise ScrapeError("The URL did not return an HTML page.")
        chunks = []
        total = 0
        for chunk in response.iter_content(8192):
            total += len(chunk)
            if total > MAX_BYTES:
                raise ScrapeError("The page is too large for this learning project (2 MB limit).")
            chunks.append(chunk)
        html = b"".join(chunks)
    except requests.RequestException as exc:
        raise ScrapeError(f"Could not fetch the website: {exc}")

    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(" ", strip=True) if soup.title else "(No page title)"
    try:
        elements = soup.select(css_selector)
    except Exception:
        raise ScrapeError("Invalid CSS selector. Example: h1, p, a, .product-title")
    rows = []
    for element in elements:
        if field == "link":
            value = element.get("href", "")
        elif field == "image":
            value = element.get("src", "")
        else:
            value = element.get_text(" ", strip=True)
        if value:
            rows.append({"tag": element.name, "value": value})
    return title, rows
