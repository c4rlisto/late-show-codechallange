from flask import Flask
from config import db, migrate, Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)

@app.route("/")
def home():
    return {"status": "Late Show API running"}

from models import Episode, Guest, Appearance

if __name__ == "__main__":
    app.run(debug=True)
