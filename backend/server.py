import os
import sys
from flask import Flask, request, send_from_directory
from config import FRONTEND, load_config
from database import init_db
from routes import api


def create_app(config_path=None):
    config = load_config(config_path)
    init_db(config)
    app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="")
    app.secret_key = config.get("session_secret", "carecart-local-session")
    app.config["CARE_CONFIG"] = config
    @app.before_request
    def attach_config():
        request.app_config = config
    app.register_blueprint(api)
    @app.get("/")
    def index():
        return send_from_directory(FRONTEND, "index.html")
    @app.get("/shop")
    @app.get("/prescriptions")
    @app.get("/account")
    @app.get("/checkout")
    def storefront_page():
        return send_from_directory(FRONTEND, "index.html")
    @app.get("/<path:path>")
    def frontend(path):
        return send_from_directory(FRONTEND, path)
    return app


if __name__ == "__main__":
    config_path = sys.argv[1] if len(sys.argv) > 1 else None
    app = create_app(config_path)
    port = int(os.getenv("PORT", "5000"))
    print("CareCart running at http://127.0.0.1:%s" % port)
    app.run(host="127.0.0.1", port=port, debug=False)
