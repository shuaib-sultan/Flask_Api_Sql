from flask import Flask
from app.routes.notes import note_root
def create_app():
  app = Flask(__name__)
  app.register_blueprint(note_root)
  return app