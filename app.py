from flask import Flask, render_template, request
from db.query import search_items

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/search")
def search():
    q = (request.args.get("q") or "").strip()
    start = (request.args.get("start") or "").strip() or None
    end = (request.args.get("end") or "").strip() or None

    if start and end and start > end:
        start, end = end, start

    results = search_items(q, start=start, end=end) if q else []
    return render_template("results.html", q=q, start=start, end=end, results=results)

if __name__ == "__main__":
    app.run(debug=True)
