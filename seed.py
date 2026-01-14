from app import app
from config import db
from models import Episode, Guest, Appearance

with app.app_context():
    db.drop_all()
    db.create_all()

    e1 = Episode(date="1/11/99", number=1)
    g1 = Guest(name="Michael J. Fox", occupation="actor")

    a1 = Appearance(rating=4, episode=e1, guest=g1)

    db.session.add_all([e1, g1, a1])
    db.session.commit()
