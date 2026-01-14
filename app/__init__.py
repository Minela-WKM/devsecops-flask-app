from flask import Flask 
import logging 
def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    from app.routes import main
    app.register_blueprint(main)
    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    return app
