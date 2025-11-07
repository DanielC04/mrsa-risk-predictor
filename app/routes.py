from flask import Blueprint, render_template, jsonify
from datetime import date, timedelta

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("index.html")


@bp.get("/api/mrsa_predictions")
def mrsa_predictions():
        """Return dummy MRSA case counts over time.

        Response JSON shape:
        {
            "series": [
                {"date": "YYYY-MM-DD", "cases": <int>},
                ...
            ]
        }
        """
        # Generate the last 12 weeks of data with a simple repeating pattern
        today = date.today()
        series = []
        base_counts = [5, 7, 9, 8, 6, 10]  # repeating pattern for dummy data
        for i in range(12):
                dt = today - timedelta(weeks=(11 - i))
                series.append({
                        "date": dt.isoformat(),
                        "cases": base_counts[i % len(base_counts)]
                })
        return jsonify({"series": series})
