# -*- coding: utf-8 -*-
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Mentor(db.Model):
    __tablename__ = "mentors"

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120), nullable=False)
    matieres = db.Column(db.String(300), nullable=False)
    filiere = db.Column(db.String(120))
    niveau = db.Column(db.String(80))
    format_mentorat = db.Column(db.String(30), nullable=False)

    disponibilites = db.relationship(
        "Disponibilite", backref="mentor", cascade="all, delete-orphan", lazy=True
    )

    def liste_matieres(self):
        return [m.strip() for m in self.matieres.split(",") if m.strip()]

    def to_dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "matieres": self.liste_matieres(),
            "filiere": self.filiere,
            "niveau": self.niveau,
            "format": self.format_mentorat,
            "disponibilites": [d.to_dict() for d in self.disponibilites],
        }


class Disponibilite(db.Model):
    __tablename__ = "disponibilites"

    id = db.Column(db.Integer, primary_key=True)
    mentor_id = db.Column(db.Integer, db.ForeignKey("mentors.id"), nullable=False)
    jour = db.Column(db.String(20), nullable=False)
    heure = db.Column(db.String(5), nullable=False)

    def to_dict(self):
        return {"jour": self.jour, "heure": self.heure}
