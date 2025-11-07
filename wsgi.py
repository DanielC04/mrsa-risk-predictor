from app import create_app

# WSGI entrypoint for servers like gunicorn
app = create_app()
