"""Tests de la version refactorisée (Travail n° 4 – tests APRÈS refactoring)."""
import pytest

import ancien_code
import demande
from demande import (ResultatDemande, est_acceptable, evaluer_demande, formater_resultat,
                     traiter_client, valider_demande)
from test_ancien_code import SCENARIOS


# ---- 1. Comportement conservé : même affichage que la version initiale --------

@pytest.mark.parametrize("args, attendu", SCENARIOS)
def test_meme_affichage_que_la_version_initiale(args, attendu, capsys):
    ancien_code.traiter_client(*args)
    avant = capsys.readouterr().out
    traiter_client(*args)
    apres = capsys.readouterr().out
    assert apres == avant
    assert apres.strip() == attendu


# ---- 2. Résultat exploitable, sans affichage ---------------------------------

def test_evaluer_demande_renvoie_un_resultat_sans_rien_afficher(capsys):
    r = evaluer_demande("Ali", 12000, 12, 3000)
    assert r == ResultatDemande(acceptable=True, erreurs=[], echeance=1000)
    assert capsys.readouterr().out == ""


def test_resultat_non_acceptable():
    r = evaluer_demande("Ali", 12000, 12, 2000)
    assert r.acceptable is False
    assert r.erreurs == []
    assert r.echeance == 1000


# ---- 3. Défauts corrigés (comportement volontairement différent) -------------

@pytest.mark.parametrize("nom", ["   ", None])
def test_nom_vide_ou_absent_refuse(nom):
    assert evaluer_demande(nom, 12000, 12, 3000).erreurs == ["NOM_INVALIDE"]


@pytest.mark.parametrize("duree", [61, 120, 12.5])
def test_duree_hors_limites_ou_non_entiere_refusee(duree):
    assert evaluer_demande("Ali", 12000, duree, 3000).erreurs == ["DUREE_INVALIDE"]


@pytest.mark.parametrize("duree", [1, 60])
def test_durees_limites_acceptees(duree):
    assert "DUREE_INVALIDE" not in valider_demande("Ali", 12000, duree, 1_000_000)


def test_toutes_les_erreurs_sont_signalees():
    r = evaluer_demande("", 0, 0, 0)
    assert r.erreurs == ["NOM_INVALIDE", "MONTANT_INVALIDE", "DUREE_INVALIDE", "REVENU_INVALIDE"]
    assert formater_resultat(r) == "Nom invalide\nMontant invalide\nDurée invalide\nRevenu invalide"


def test_taux_negatif_refuse():
    assert evaluer_demande("Ali", 12000, 12, 3000, taux_mensuel=-0.01).erreurs == ["TAUX_INVALIDE"]


def test_les_interets_sont_pris_en_compte():
    # Ancienne formule : 1 000 000 / 12 = 83 333,33 <= 85 750 -> « acceptable » (à tort)
    # Avec intérêts (1 %/mois) : 88 848,79 > 85 750 (35 % de 245 000) -> non acceptable
    r = evaluer_demande("Ali", 1_000_000, 12, 245_000, taux_mensuel=0.01)
    assert r.echeance == pytest.approx(88848.79)
    assert r.acceptable is False


# ---- 4. Décision et seuil centralisé -----------------------------------------

def test_seuil_inclus():
    assert est_acceptable(350, 1000) is True
    assert est_acceptable(350.01, 1000) is False


def test_changer_le_seuil_ne_demande_qu_une_modification(monkeypatch):
    # Passage de 35 % à 30 % : une seule constante à modifier.
    monkeypatch.setattr(demande, "SEUIL_ENDETTEMENT", 0.30)
    assert evaluer_demande("Ali", 12000, 12, 3000).acceptable is False   # 1 000 > 900
