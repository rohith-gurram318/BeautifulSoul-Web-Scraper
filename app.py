from flask import Flask, render_template, request, send_file, flash
from scraper import scrape_page, ScrapeError
from exporter import save_csv, save_json
from pathlib import Path
from urllib.parse import urlparse
import uuid

app = Flask(__name__)
app.secret_key = "change-this-development-secret"
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    page_title = ""
    source_url = ""
    if request.method == "POST":
        source_url = request.form.get("url", "").strip()
        selector = request.form.get("selector", "").strip() or "a"
        field = request.form.get("field", "text")
        try:
            page_title, results = scrape_page(source_url, selector, field)
            if not results:
                flash("No matching elements were found. Check your CSS selector.", "warning")
            else:
                token = uuid.uuid4().hex[:10]
                csv_path = OUTPUT_DIR / f"scrape_{token}.csv"
                json_path = OUTPUT_DIR / f"scrape_{token}.json"
                save_csv(results, csv_path)
                save_json(results, json_path)
                return render_template(
                    "index.html", results=results, page_title=page_title,
                    source_url=source_url, csv_file=csv_path.name,
                    json_file=json_path.name, selector=selector, field=field
                )
        except ScrapeError as exc:
            flash(str(exc), "danger")
        except Exception:
            flash("An unexpected error occurred. Check the URL and try again.", "danger")
    return render_template("index.html", results=results, page_title=page_title,
                           source_url=source_url, selector="a", field="text")

@app.route("/download/<filename>")
def download(filename):
    # Only serve files created in the output directory.
    if Path(filename).name != filename or not filename.endswith((".csv", ".json")):
        flash("Invalid download request.", "danger")
        return render_template("index.html", results=[])
    path = OUTPUT_DIR / filename
    if not path.is_file():
        flash("That export file no longer exists.", "warning")
        return render_template("index.html", results=[])
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
