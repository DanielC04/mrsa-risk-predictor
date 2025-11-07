from flask import Flask


def create_app(config_object: str | None = None) -> Flask:
    """
    Application factory for the Flask app.

    Args:
        config_object: Optional import path to a config object.

    Returns:
        A configured Flask application instance.
    """
    app = Flask(__name__, instance_relative_config=True)

    # Default configuration
    app.config.from_mapping(
        SECRET_KEY="dev",  # replace in production
    )

    # Optional external config
    if config_object:
        app.config.from_object(config_object)

    # Register blueprints
    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    # Health check route (simple uptime check)
    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    return app
