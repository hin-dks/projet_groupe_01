
import pytest
import pandas as pd
import numpy as np

from utils import (
    supprimer_doublons,
    verifier_qualite,
    supprimer_valeur_specifique,
    gerer_valeurs_manquantes,
    detecter_valeurs_invalides,
    supprimer_valeurs_invalides,
    filtrer_donnees,
    detecter_valeurs_aberrantes,
    calculer_statistiques_groupees,
    creer_sous_tableau,
    fusionner_sous_tableaux,
    calculer_comparaison_taux,
    DatasetExplorer
)



# ==========================================
# 1. DONNEES DE TEST
# ==========================================

@pytest.fixture
def donnees():

    return pd.DataFrame({
        "age_group": ["Jeunes", "Jeunes", "Adultes", "Adultes", "Seniors"],
        "injury_mechanism": ["Chute", "Accident", "Chute", "Accident", "Chute"],
        "estimated_count": [100, 200, 300, 400, 500],
        "rate_per_100k": [10, 20, 30, 40, 50],
        "type": ["Urgences", "Hospitalisation", "Urgences", "Décès", "Décès"]
    })


# ==========================================
# 2. TESTS DES FONCTIONS GENERALES
# ==========================================

def test_supprimer_doublons():

    df = pd.DataFrame({
        "nom": ["A", "B", "A"],
        "age": [20, 30, 20]
    })

    resultat = supprimer_doublons(df)

    assert len(resultat) == 2


def test_verifier_qualite(donnees):

    resultat = verifier_qualite(donnees)

    assert isinstance(resultat, pd.DataFrame)
    assert "valeurs_manquantes" in resultat.columns
    assert "doublons" in resultat.columns


def test_supprimer_valeur_specifique(donnees):

    resultat = supprimer_valeur_specifique(
        donnees, "age_group", "Jeunes"
    )

    assert "Jeunes" not in resultat["age_group"].values


def test_gerer_valeurs_manquantes():

    df = pd.DataFrame({
        "age": [20, np.nan, 40],
        "nom": ["A", None, "B"]
    })

    resultat = gerer_valeurs_manquantes(
        df, ["age"], methode="mean"
    )

    assert resultat["age"].isna().sum() == 0
    assert resultat["age"].iloc[1] == 30


def test_gerer_valeurs_manquantes_median():

    df = pd.DataFrame({"age": [20, np.nan, 40]})

    resultat = gerer_valeurs_manquantes(
        df, ["age"], methode="median"
    )

    assert resultat["age"].iloc[1] == 30


def test_gerer_valeurs_manquantes_mode():

    df = pd.DataFrame({"ville": ["Paris", None, "Paris", "Lyon"]})

    resultat = gerer_valeurs_manquantes(
        df, ["ville"], methode="mode"
    )

    assert resultat["ville"].isna().sum() == 0
    assert resultat["ville"].iloc[1] == "Paris"


def test_gerer_valeurs_manquantes_drop():

    df = pd.DataFrame({"age": [20, np.nan, 40]})

    resultat = gerer_valeurs_manquantes(
        df, ["age"], methode="drop"
    )

    assert len(resultat) == 2

def test_detecter_valeurs_invalides(donnees):

    resultat = detecter_valeurs_invalides(
        donnees,
        ["estimated_count"],
        seuil=0
    )

    assert resultat.sum() == 0


def test_supprimer_valeurs_invalides():

    df = pd.DataFrame({"age": [10, 20, 30, 40]})

    resultat = supprimer_valeurs_invalides(
        df, ["age"], seuil=20
    )

    assert (resultat["age"] > 20).all()


def test_filtrer_donnees(donnees):

    resultat = filtrer_donnees(
        donnees,
        filtres={"age_group": "Jeunes"}
    )

    assert len(resultat) == 2


def test_filtrer_intervalles(donnees):

    resultat = filtrer_donnees(
        donnees,
        intervalles={"rate_per_100k": (20, 40)}
    )

    assert resultat["rate_per_100k"].between(20, 40).all()


def test_detecter_valeurs_aberrantes():

    df = pd.DataFrame({
        "prix": [10, 11, 12, 13, 14, 100]
    })

    resultat = detecter_valeurs_aberrantes(df, "prix")

    assert 100 in resultat["prix"].values


def test_calculer_statistiques_groupees(donnees):

    resultat = calculer_statistiques_groupees(
        donnees,
        "age_group",
        "estimated_count",
        "mean"
    )

    assert resultat["Jeunes"] == 150
    assert resultat["Adultes"] == 350


def test_creer_sous_tableau(donnees):

    resultat = creer_sous_tableau(
        donnees,
        "age_group",
        ["Jeunes", "Adultes"]
    )

    assert set(resultat["age_group"].unique()) == {
        "Jeunes", "Adultes"
    }


def test_fusionner_sous_tableaux(donnees):

    df1 = donnees[donnees["age_group"] == "Jeunes"]
    df2 = donnees[donnees["age_group"] == "Adultes"]

    resultat = fusionner_sous_tableaux(
        [df1, df2],
        "injury_mechanism",
        "estimated_count",
        ["Jeunes", "Adultes"]
    )

    assert "Groupe" in resultat.columns
    assert set(resultat["Groupe"].unique()) == {
        "Jeunes", "Adultes"
    }


def test_calculer_comparaison_taux(donnees):

    resultat = calculer_comparaison_taux(
        donnees,
        "age_group",
        "type",
        "rate_per_100k"
    )

    assert isinstance(resultat, pd.DataFrame)
    assert "age_group" in resultat.columns
    assert "type" in resultat.columns
    assert "rate_per_100k" in resultat.columns


# ==========================================
# 3. TESTS DE LA CLASSE DATASET EXPLORER
# ==========================================

def test_charger_donnees(tmp_path):

    df = pd.DataFrame({
        "age": [20, 30, 40]
    })

    chemin = tmp_path / "test.csv"
    df.to_csv(chemin, index=False)

    explorer = DatasetExplorer(chemin)

    resultat = explorer.charger_donnees()

    assert isinstance(resultat, pd.DataFrame)
    assert len(resultat) == 3


def test_verifier_dataset():

    explorer = DatasetExplorer()

    with pytest.raises(ValueError):
        explorer.verifier_dataset()


def test_nettoyer_doublons(tmp_path):

    df = pd.DataFrame({
        "age": [20, 20, 30]
    })

    chemin = tmp_path / "test.csv"
    df.to_csv(chemin, index=False)

    explorer = DatasetExplorer(chemin)
    explorer.charger_donnees()

    resultat = explorer.nettoyer_doublons()

    assert len(resultat) == 2


def test_sous_tableau(donnees, tmp_path):

    chemin = tmp_path / "test.csv"
    donnees.to_csv(chemin, index=False)

    explorer = DatasetExplorer(chemin)
    explorer.charger_donnees()

    resultat = explorer.sous_tableau(
        "age_group", "Jeunes"
    )

    assert len(resultat) == 2


def test_comparer_taux(donnees, tmp_path):

    chemin = tmp_path / "test.csv"
    donnees.to_csv(chemin, index=False)

    explorer = DatasetExplorer(chemin)
    explorer.charger_donnees()

    resultat = explorer.comparer_taux(
        "age_group",
        "type",
        "rate_per_100k"
    )

    assert isinstance(resultat, pd.DataFrame)
    assert len(resultat) == 5
