# -*- coding: utf-8 -*-
from datetime import datetime

TOLERANCE_HEURES = 1


def _normaliser(texte):
    return texte.strip().lower()


def _parse_heure(heure_str):
    return datetime.strptime(heure_str, "%H:%M")


def competences_communes(matieres_mentor, matieres_recherchees):
    recherchees_norm = {_normaliser(m) for m in matieres_recherchees}
    return [m for m in matieres_mentor if _normaliser(m) in recherchees_norm]


def meilleur_creneau(disponibilites_mentor, jour_souhaite, heure_souhaitee):
    jour_norm = _normaliser(jour_souhaite)
    heure_cible = _parse_heure(heure_souhaitee)

    meilleur = None
    meilleur_ecart = None

    for creneau in disponibilites_mentor:
        if _normaliser(creneau["jour"]) != jour_norm:
            continue
        heure_mentor = _parse_heure(creneau["heure"])
        ecart = abs((heure_mentor - heure_cible).total_seconds()) / 60
        if ecart <= TOLERANCE_HEURES * 60:
            if meilleur_ecart is None or ecart < meilleur_ecart:
                meilleur = creneau
                meilleur_ecart = ecart

    return meilleur, meilleur_ecart


def calculer_score(matieres_communes, matieres_recherchees, ecart_minutes):
    if not matieres_recherchees:
        score_competences = 0
    else:
        score_competences = len(matieres_communes) / len(matieres_recherchees)

    tolerance_minutes = TOLERANCE_HEURES * 60
    if ecart_minutes is None:
        score_horaire = 0
    else:
        score_horaire = max(0, 1 - (ecart_minutes / tolerance_minutes))

    score_final = (score_competences * 0.6 + score_horaire * 0.4) * 100
    return round(score_final)


def rechercher_mentors(mentors, matieres_recherchees, jour_souhaite, heure_souhaitee, filiere=None):
    resultats = []

    for mentor in mentors:
        communes = competences_communes(mentor["matieres"], matieres_recherchees)
        if not communes:
            continue

        creneau, ecart = meilleur_creneau(mentor["disponibilites"], jour_souhaite, heure_souhaitee)
        if creneau is None:
            continue

        score = calculer_score(communes, matieres_recherchees, ecart)

        if filiere and _normaliser(filiere) == _normaliser(mentor.get("filiere", "")):
            score = min(100, score + 5)

        resultats.append({
            "id": mentor["id"],
            "nom": mentor["nom"],
            "matieres_communes": communes,
            "creneau_compatible": f'{creneau["jour"]} {creneau["heure"]}',
            "disponibilites": mentor["disponibilites"],
            "format": mentor["format"],
            "filiere": mentor.get("filiere", ""),
            "niveau": mentor.get("niveau", ""),
            "score": score,
        })

    resultats.sort(key=lambda r: r["score"], reverse=True)
    return resultats
