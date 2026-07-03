# -*- coding: utf-8 -*-
"""
app.py
------
Application Flask - IFRI_MentorLink (version rattrapage, sans authentification).

Une seule page permettant à un mentoré de rechercher des mentors compatibles
selon les matières recherchées et la disponibilité horaire souhaitée.
"""

import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

from models import db, Mentor
from matching import rechercher_mentors

load_dotenv()

app = Flask(__name__)

# Configuration de la base de données PostgreSQL
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/mentorlink_db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def index():
    """Page unique : formulaire de recherche + zone de résultats (gérée en JS/AJAX)."""
    filieres = sorted({m.filiere for m in Mentor.query.all() if m.filiere})
    return render_template("index.html", filieres=filieres)


@app.route("/api/rechercher", methods=["POST"])
def api_rechercher():
    """
    Endpoint de matching. Reçoit un JSON :
    {
        "matieres": "Python, Django",
        "jour": "Lundi",
        "heure": "14:00",
        "filiere": "IA"   (optionnel)
    }
    """
    data = request.get_json(silent=True) or {}

    matieres_brut = data.get("matieres", "")
    jour = data.get("jour", "").strip()
    heure = data.get("heure", "").strip()
    filiere = data.get("filiere", "").strip() or None

    matieres_recherchees = [m.strip() for m in matieres_brut.split(",") if m.strip()]

    if not matieres_recherchees or not jour or not heure:
        return jsonify({
            "erreur": "Veuillez renseigner au moins une matière, un jour et une heure."
        }), 400

    mentors = [m.to_dict() for m in Mentor.query.all()]

    resultats = rechercher_mentors(
        mentors=mentors,
        matieres_recherchees=matieres_recherchees,
        jour_souhaite=jour,
        heure_souhaitee=heure,
        filiere=filiere,
    )

    return jsonify({"resultats": resultats, "total": len(resultats)})


if __name__ == "__main__":
    app.run(debug=True)