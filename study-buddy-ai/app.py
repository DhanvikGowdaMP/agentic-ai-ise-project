import logging
import os
from flask import Flask, jsonify, render_template
from dotenv import load_dotenv
from routes.api import api

def create_app():
    load_dotenv()
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
    app.config["JSON_SORT_KEYS"] = False
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
    app.register_blueprint(api, url_prefix="/api")

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "service": "StudyBuddy AI"})

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify({"error": "Request is too large. Please shorten your input."}), 413

    @app.errorhandler(404)
    def not_found(_error):
        if app.request_class:
            return jsonify({"error": "The requested resource was not found."}), 404

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", 5000)), debug=os.getenv("FLASK_DEBUG") == "1")
