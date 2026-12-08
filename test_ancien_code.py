"""Tests de caractérisation de la version initiale (Travail n° 4 – tests AVANT refactoring).

Ils figent le comportement actuel de ancien_code.py, y compris ses défauts
(signalés « DÉFAUT »), afin de vérifier ensuite ce que le refactoring conserve
et ce qu'il corrige volontairement.
"""
import pytest

from ancien_code import traiter_client, traiter_client2

FONCTIONS = [traiter_client, traiter_client2]

SCENARIOS = [
    # (nom, montant, duree, revenu)  -> texte affiché
    (("Ali", 12000, 12, 3000), "Demande acceptable"),       # 1 000 <= 1 050
    (("Ali", 12000, 12, 2000), "Demande non acceptable"),   # 1 000 >  700
    (("Ali", 4200, 12, 1000), "Demande acceptable"),        # 350 = 35 % : limite incluse
    (("", 12000, 12, 3000), "Nom invalide"),
    (("Ali", 0, 12, 3000), "Montant invalide"),
    (("Ali", -5, 12, 3000), "Montant invalide"),
    (("Ali", 12000, 0, 3000), "Durée invalide"),
    (("Ali", 12000, 12, 0), "Revenu invalide"),
]


def sortie(fonction, args, capsys):
    resultat = fonction(*args)
    return resultat, capsys.readouterr().out.strip()


@pytest.mark.parametrize("fonction", FONCTIONS)
@pytest.mark.parametrize("args, attendu", SCENARIOS)
def test_comportement_initial(fonction, args, attendu, capsys):
    resultat, texte = sortie(fonction, args, capsys)
    assert texte == attendu
    assert resultat is None          # DÉFAUT : rien n'est renvoyé, tout passe par print()


@pytest.mark.parametrize("fonction", FONCTIONS)
def test_defaut_nom_espaces_accepte(fonction, capsys):
    assert sortie(fonction, ("   ", 12000, 12, 3000), capsys)[1] == "Demande acceptable"


@pytest.mark.parametrize("fonction", FONCTIONS)
def test_defaut_nom_absent_accepte(fonction, capsys):
    assert sortie(fonction, (None, 12000, 12, 3000), capsys)[1] == "Demande acceptable"


@pytest.mark.parametrize("fonction", FONCTIONS)
def test_defaut_duree_superieure_a_60_acceptee(fonction, capsys):
    assert sortie(fonction, ("Ali", 12000, 120, 3000), capsys)[1] == "Demande acceptable"


@pytest.mark.parametrize("fonction", FONCTIONS)
def test_defaut_duree_non_entiere_acceptee(fonction, capsys):
    assert sortie(fonction, ("Ali", 12000, 12.5, 3000), capsys)[1] == "Demande acceptable"


@pytest.mark.parametrize("fonction", FONCTIONS)
def test_defaut_seule_la_premiere_erreur_est_signalee(fonction, capsys):
    assert sortie(fonction, ("", 0, 0, 0), capsys)[1] == "Nom invalide"
