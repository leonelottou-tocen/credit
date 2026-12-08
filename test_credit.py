"""Tests du calcul de l'échéance mensuelle (scénarios T01 à T08 de l'énoncé)."""
import pytest

from credit import calculer_echeance


def test_t01_taux_positif():
    assert calculer_echeance(1_000_000, 0.01, 12) == pytest.approx(88848.79)


def test_t02_taux_nul():
    assert calculer_echeance(120_000, 0, 12) == 10000


def test_t03_capital_zero():
    with pytest.raises(ValueError):
        calculer_echeance(0, 0.01, 12)


def test_t04_capital_negatif():
    with pytest.raises(ValueError):
        calculer_echeance(-1000, 0.01, 12)


def test_t05_taux_negatif():
    with pytest.raises(ValueError):
        calculer_echeance(1000, -0.01, 12)


def test_t06_duree_zero():
    with pytest.raises(ValueError):
        calculer_echeance(1000, 0.01, 0)


def test_t07_duree_negative():
    with pytest.raises(ValueError):
        calculer_echeance(1000, 0.01, -12)


def test_t08_duree_non_entiere():
    with pytest.raises(ValueError):
        calculer_echeance(1000, 0.01, 12.5)
