# -*- coding: utf-8 -*-
from app import app
from models import db, Mentor, Disponibilite


MENTORS_DEMO = [
    {
        "nom": "Jean Dossou",
        "matieres": "Python,Bases de données,Algorithmique",
        "filiere": "Génie Logiciel",
        "niveau": "Licence 3",
        "format_mentorat": "En ligne",
        "disponibilites": [
            {"jour": "Lundi", "heure": "14:00"},
            {"jour": "Mercredi", "heure": "10:00"},
        ],
    },
    {
        "nom": "Awa Toko",
        "matieres": "Python,Django,Git",
        "filiere": "Intelligence Artificielle",
        "niveau": "Licence 3",
        "format_mentorat": "Présentiel",
        "disponibilites": [
            {"jour": "Lundi", "heure": "15:00"},
            {"jour": "Jeudi", "heure": "09:00"},
        ],
    },
    {
        "nom": "Koffi Adja",
        "matieres": "Réseaux,Sécurité,Linux",
        "filiere": "Systèmes Embarqués & IoT",
        "niveau": "Master 1",
        "format_mentorat": "Les deux",
        "disponibilites": [
            {"jour": "Mardi", "heure": "09:00"},
            {"jour": "Vendredi", "heure": "13:00"},
        ],
    },
    {
        "nom": "Sarah Houngbo",
        "matieres": "JavaScript,React,UI/UX",
        "filiere": "Système d'Information",
        "niveau": "Licence 2",
        "format_mentorat": "En ligne",
        "disponibilites": [
            {"jour": "Mercredi", "heure": "16:00"},
            {"jour": "Samedi", "heure": "10:00"},
        ],
    },
]


def seed():
    with app.app_context():
        db.create_all()

        if Mentor.query.count() > 0:
            print("La base contient déjà des mentors. Aucune donnée ajoutée.")
            return

        for data in MENTORS_DEMO:
            mentor = Mentor(
                nom=data["nom"],
                matieres=data["matieres"],
                filiere=data["filiere"],
                niveau=data["niveau"],
                format_mentorat=data["format_mentorat"],
            )
            for dispo in data["disponibilites"]:
                mentor.disponibilites.append(
                    Disponibilite(jour=dispo["jour"], heure=dispo["heure"])
                )
            db.session.add(mentor)

        db.session.commit()
        print(f"{len(MENTORS_DEMO)} mentors ajoutés avec succès.")


if __name__ == "__main__":
    seed()