from flask import Flask, render_template, request
from pathlib import Path
import sqlite3

from database import Database
from search_service import CompetitorSearchService


app = Flask(__name__)

database = Database(Path(__file__).with_name("scraper.db"))
search_service = CompetitorSearchService(database)


@app.route("/", methods=["GET", "POST"])
def home():

    results = []
    message = ""
    name = ""

    if request.method == "POST":

        name = request.form.get("competitor", "").strip()

        try:
            results = search_service.search_competitor(name)

            if not results:
                message = "No results found."

        except ValueError as error:
            message = str(error)

        except sqlite3.Error:
            app.logger.exception("Database search failed")
            message = "A database error occurred."

    return render_template(
        "index.html",
        results=results,
        message=message,
        name=name
    )


if __name__ == "__main__":
    database.initialize()
    database.add_sample_data()
    app.run(debug=True)