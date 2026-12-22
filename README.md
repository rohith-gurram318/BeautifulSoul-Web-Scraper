# BeautifulSoul — Web Scraper

A beginner-friendly Python web scraper with a Flask interface. It fetches a public HTML page using Requests, parses it with BeautifulSoup, and exports extracted values to CSV and JSON.

## Features
- Enter a public website URL.
- Choose a CSS selector such as `h1`, `p`, `a`, `.quote`, or `.product-title`.
- Extract text, `href` links, or image `src` values.
- View results in a table.
- Download CSV and JSON exports.
- Basic URL validation, timeout, response-size limit, and robots.txt check.

## Requirements
- Python 3.10 or newer (Python 3.12 recommended)
- VS Code or another editor
- Internet connection for scraping public websites

## Windows setup (PowerShell)
```powershell
cd BeautifulSoul_Web_Scraper
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
If PowerShell blocks activation, use Command Prompt:
```cmd
.venv\Scripts\activate.bat
```
Or run without activation:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser. Stop the server with Ctrl+C.

## Example
Try `https://quotes.toscrape.com/` with selector `.quote` and extraction type `Text`, after checking the target site's current robots.txt and terms.

## Project structure
```text
BeautifulSoul_Web_Scraper/
├── app.py
├── scraper.py
├── exporter.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── output/
│   └── .gitkeep
└── tests/
    └── test_scraper.py
```

## How it works
1. Flask receives the URL, selector, and extraction mode from the form.
2. `scraper.py` validates the URL, checks robots.txt, and fetches the page.
3. BeautifulSoup parses HTML and selects matching elements.
4. `exporter.py` saves results to CSV and JSON.
5. Flask renders the results and provides download links.

## Important responsible-use notes
- Scrape only public pages you are authorized to access.
- Read the site's terms and robots.txt; do not treat robots.txt as legal permission.
- Do not bypass logins, CAPTCHAs, paywalls, access controls, or anti-bot protections.
- Avoid collecting personal or sensitive information.
- Use reasonable request rates and stop if a site asks you to stop.
- This is a learning project, not a production-grade crawler. The built-in Flask development server is for local development only.

## Troubleshooting
- `ModuleNotFoundError`: activate `.venv` and run `pip install -r requirements.txt`.
- Connection/timeout: verify your internet connection and target URL.
- No results: inspect the page HTML and adjust the CSS selector.
- Robots warning: choose another site or path that permits automated access.
- `python` not recognized: try `py` on Windows.

## Learning resources
- Python tutorial: https://docs.python.org/3/tutorial/
- Beautiful Soup documentation: https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- Requests documentation: https://requests.readthedocs.io/
- Flask quickstart: https://flask.palletsprojects.com/en/stable/quickstart/
- Pandas getting started: https://pandas.pydata.org/docs/getting_started/
