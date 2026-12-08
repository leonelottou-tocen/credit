"""Calcul de l'échéance mensuelle constante d'un crédit."""

DECIMALES = 2


class ParametreCreditInvalide(ValueError):
    """Un paramètre du crédit (capital, taux ou durée) est invalide."""


def valider_parametres(capital: float, taux_mensuel: float, duree_mois: int) -> None:
    """Lève ParametreCreditInvalide si un paramètre du crédit est invalide."""
    if capital <= 0:
        raise ParametreCreditInvalide("Le capital doit être strictement positif")
    if taux_mensuel < 0:
        raise ParametreCreditInvalide("Le taux mensuel doit être positif ou nul")
    if not isinstance(duree_mois, int) or isinstance(duree_mois, bool):
        raise ParametreCreditInvalide("La durée doit être un nombre entier de mois")
    if duree_mois <= 0:
        raise ParametreCreditInvalide("La durée doit être strictement positive")


def echeance_taux_nul(capital: float, duree_mois: int) -> float:
    """Échéance sans intérêts : C / n."""
    return capital / duree_mois


def echeance_taux_positif(capital: float, taux_mensuel: float, duree_mois: int) -> float:
    """Échéance constante avec intérêts : C × i / (1 − (1 + i)^−n)."""
    return capital * taux_mensuel / (1 - (1 + taux_mensuel) ** -duree_mois)


def calculer_echeance(capital: float, taux_mensuel: float, duree_mois: int) -> float:
    """Retourne l'échéance mensuelle constante, arrondie à 2 décimales.

    capital      : montant emprunté (C), strictement positif
    taux_mensuel : taux d'intérêt mensuel en décimal (i), 0.01 pour 1 %
    duree_mois   : nombre d'échéances (n), entier strictement positif
    """
    valider_parametres(capital, taux_mensuel, duree_mois)
    if taux_mensuel == 0:
        echeance = echeance_taux_nul(capital, duree_mois)
    else:
        echeance = echeance_taux_positif(capital, taux_mensuel, duree_mois)
    return round(echeance, DECIMALES)
