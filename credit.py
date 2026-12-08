"""Calcul de l'échéance mensuelle constante d'un crédit."""


def valider_parametres(capital, taux_mensuel, duree_mois):
    """Lève ValueError si un paramètre du crédit est invalide."""
    if capital <= 0:
        raise ValueError("Le capital doit être strictement positif")
    if taux_mensuel < 0:
        raise ValueError("Le taux mensuel doit être positif ou nul")
    if not isinstance(duree_mois, int) or isinstance(duree_mois, bool):
        raise ValueError("La durée doit être un nombre entier de mois")
    if duree_mois <= 0:
        raise ValueError("La durée doit être strictement positive")


def calculer_echeance(capital, taux_mensuel, duree_mois):
    """Retourne l'échéance mensuelle constante, arrondie à 2 décimales.

    capital      : montant emprunté (C), strictement positif
    taux_mensuel : taux d'intérêt mensuel en décimal (i), 0.01 pour 1 %
    duree_mois   : nombre d'échéances (n), entier strictement positif
    """
    valider_parametres(capital, taux_mensuel, duree_mois)
    if taux_mensuel == 0:
        echeance = capital / duree_mois
    else:
        echeance = capital * taux_mensuel / (1 - (1 + taux_mensuel) ** -duree_mois)
    return round(echeance, 2)
