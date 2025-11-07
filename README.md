# Medical Data Hackathon – Model MRSA risks using a simple Lasso
## The model and its performance
We use a simple logistic model (placeholder), and visualize predicted MRSA cases over time on the homepage.

## Project structure
```
medical_data_hackathon/
├── app/
│   ├── __init__.py          # create_app factory + /health
│   ├── routes.py            # main blueprint + index route
│   ├── templates/
│   │   ├── base.html
│   │   └── index.html
│   └── static/
│       ├── css/theme.css
│       └── js/main.js
├── wsgi.py                  # WSGI entry point (gunicorn)
├── requirements.txt
└── README.md
```

## Quickstart

### 1) Create and activate a virtual environment (recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Run the app (Flask CLI)
```bash
export FLASK_APP="app:create_app"
export FLASK_ENV=development  # optional auto-reload & debug
flask run --port 5000
```
Visit http://127.0.0.1:5000

Alternatively, run with Python directly:
```bash
python -c "from app import create_app; create_app().run(debug=True)"
```

Or with gunicorn (production-style):
```bash
gunicorn -w 2 -b 0.0.0.0:5000 wsgi:app
```

## Theming notes
- Colors are approximate to a Mount Sinai-inspired palette: blues, teal, magenta, purple.
- No official logos or protected marks are included.
- Adjust variables in `static/css/theme.css` to tune the look.

## Next steps
- Add data ingestion and auth (Flask-Login / OAuth) as needed.
- Add a blueprint for APIs and a frontend charting library (e.g., Chart.js). (Chart.js added for dashboard line chart)
- Configure production settings and secrets via environment variables.

## New API

- `GET /api/mrsa_predictions`
	- Returns dummy weekly MRSA case counts. Response shape:
		```json
		{
			"series": [
				{ "date": "2025-08-15", "cases": 7 },
				{ "date": "2025-08-22", "cases": 9 }
			]
		}
		```
	- Used by the homepage chart. Replace with your real prediction service when available.
