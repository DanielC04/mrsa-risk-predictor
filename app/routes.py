from flask import Blueprint, render_template, jsonify, request
from datetime import date, timedelta
from prediction import predict_mrsa_risk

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


@bp.post("/predict")
def predict():
    """Accept patient form data and return a risk score.

    Expects form-encoded data from the intake form. Returns JSON like:
    { "risk": 0.42 }
    """
    form = request.form

    def to_int(name):
        try:
            return int(form.get(name)) if form.get(name) not in (None, "") else None
        except ValueError:
            return None

    def to_float(name):
        try:
            return float(form.get(name)) if form.get(name) not in (None, "") else None
        except ValueError:
            return None

    payload = {
        # General
        "patient_id": form.get("patient_id"),
        "first_name": form.get("first_name"),
        "last_name": form.get("last_name"),
        "age": to_int("age"),
        "sex": form.get("sex"),
        "zip": form.get("zip"),
        # Basic health
        "weight_kg": to_float("weight_kg"),
        "height_cm": to_float("height_cm"),
        "bmi": to_float("bmi"),
        "temperature_c": to_float("temperature_c"),
        "systolic_bp": to_int("systolic_bp"),
        "diastolic_bp": to_int("diastolic_bp"),
        "heart_rate": to_int("heart_rate"),
        "comorbidities": form.getlist("comorbidities"),
        "smoker_status": form.get("smoker_status"),
        # MRSA history and antibiotics
        "mrsa_last_180": form.get("mrsa_last_180"),
        "antibiotics": form.getlist("antibiotics[]"),
        "other_antibiotics": form.get("other_antibiotics"),
    }

    # Call the model/predictor
    try:
        risk = float(predict_mrsa_risk(payload))
    except Exception:
        # If the model errors, return a safe default
        return jsonify({"risk": None, "error": "prediction_failed"}), 500

    # Clamp to [0,1] just in case
    risk = max(0.0, min(1.0, risk))
    return jsonify({"risk": risk})
