import os
import logging
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv
from src.db import init_db
from src.routes.user import user_route
from src.routes.notification import notification_route

def create_app():
    # Load environment variables
    load_dotenv(os.path.join(os.path.dirname(__file__), '..', 'config', '.env'))
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

    # Config from settings.py
    app.config.from_object('config.settings.Config')
    init_db(app)

    # Logging setup
    log_level = app.config.get('LOG_LEVEL', 'INFO').upper()
    logging.basicConfig(level=log_level)
    logger = logging.getLogger(__name__)

    # Register blueprints
    app.register_blueprint(user_route, url_prefix="/user")
    app.register_blueprint(notification_route, url_prefix="/send")

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.errorhandler(404)
    def not_found(error):
        logger.warning(f"404 Not Found: {error}")
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        logger.error(f"500 Internal Server Error: {error}")
        return jsonify({"error": "Internal server error"}), 500

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5555, debug=app.config.get('DEBUG', False))
