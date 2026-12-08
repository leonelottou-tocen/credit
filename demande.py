"""Évaluation d'une demande de crédit – version refactorisée de ancien_code.py (Travail n° 4).

Quatre responsabilités séparées :
    1. validation des données   -> valider_demande
    2. calcul de l'échéance     -> credit.calculer_echeance (Travail n° 2)
    3. décision d'acceptabilité -> est_acceptable
    4. présentation du résultat -> formater_resultat
evaluer_demande enchaîne 1 à 3 et renvoie un résultat exploitable (sans print).
"""
from dataclasses import dataclass, field

from credit import calculer_echeance

SEUIL_ENDETTEMENT = 0.35     # part maximale du revenu consacrée à l'échéance
DUREE_MAX_MOIS = 60

# Codes d'erreur -> messages affichés (mêmes textes que la version initiale)
MESSAGES = {
    "NOM_INVALIDE": "Nom invalide",
    "MONTANT_INVALIDE": "Montant invalide",
    "DUREE_INVALIDE": "Durée invalide",
    "REVENU_INVALIDE": "Revenu invalide",
    "TAUX_INVALIDE": "Taux invalide",
}


@dataclass
class ResultatDemande:
    acceptable: bool
    erreurs: list = field(default_factory=list)   # codes de MESSAGES ; vide si données valides
    echeance: float | None = None                 # None si les données sont invalides


# ---- 1. Validation -----------------------------------------------------------

def valider_demande(nom, montant, duree, revenu, taux_mensuel=0):
    """Retourne la liste de TOUTES les erreurs de saisie (vide si tout est valide)."""
    erreurs = []
    if not isinstance(nom, str) or not nom.strip():
        erreurs.append("NOM_INVALIDE")
    if montant <= 0:
        erreurs.append("MONTANT_INVALIDE")
    if not isinstance(duree, int) or isinstance(duree, bool) or not 1 <= duree <= DUREE_MAX_MOIS:
        erreurs.append("DUREE_INVALIDE")
    if revenu <= 0:
        erreurs.append("REVENU_INVALIDE")
    if taux_mensuel < 0:
        erreurs.append("TAUX_INVALIDE")
    return erreurs


# ---- 3. Décision -------------------------------------------------------------

def est_acceptable(echeance, revenu):
    """La demande est acceptable si l'échéance ne dépasse pas le seuil d'endettement."""
    return echeance <= revenu * SEUIL_ENDETTEMENT


# ---- Enchaînement (validation -> calcul -> décision) --------------------------

def evaluer_demande(nom, montant, duree, revenu, taux_mensuel=0):
    """Évalue une demande et renvoie un ResultatDemande, sans rien afficher."""
    erreurs = valider_demande(nom, montant, duree, revenu, taux_mensuel)
    if erreurs:
        return ResultatDemande(acceptable=False, erreurs=erreurs)
    echeance = calculer_echeance(montant, taux_mensuel, duree)
    return ResultatDemande(acceptable=est_acceptable(echeance, revenu), echeance=echeance)


# ---- 4. Présentation ---------------------------------------------------------

def formater_resultat(resultat):
    """Texte destiné à l'utilisateur (seule fonction qui produit du texte)."""
    if resultat.erreurs:
        return "\n".join(MESSAGES[code] for code in resultat.erreurs)
    return "Demande acceptable" if resultat.acceptable else "Demande non acceptable"


def traiter_client(nom, montant, duree, revenu, taux_mensuel=0):
    """Point d'entrée compatible avec l'ancienne version : affiche le résultat."""
    print(formater_resultat(evaluer_demande(nom, montant, duree, revenu, taux_mensuel)))
