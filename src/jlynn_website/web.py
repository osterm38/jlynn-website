"""Flask application factory and entry point for the Jennifer Lynn, LCSW website."""

import logging
import os

from flask import Flask, render_template

logger = logging.getLogger(__name__)


def create_app() -> Flask:
    """Create and configure the Flask application.

    Returns:
        A fully configured Flask app instance.
    """
    app = Flask(__name__, template_folder="templates", static_folder="static")

    @app.route("/")
    def index() -> str:
        """Serve the single-page application root."""
        return render_template("index.html")

    return app


def main() -> None:
    """Entry point for the ``jlynn-web`` console script.

    Reads ``HOST`` and ``PORT`` from the environment (defaulting to
    ``127.0.0.1`` and ``5000`` respectively) and starts the Flask
    development server.
    """
    logging.basicConfig(level=logging.INFO)
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app = create_app()
    logger.info("Starting jlynn-web on %s:%s", host, port)
    app.run(host=host, port=port)
