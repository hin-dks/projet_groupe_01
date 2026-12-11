
import pandas as pd
import numpy as np
from pathlib import Path


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datas"

DATA_PATH = DATA_DIR / "diamonds.csv"
TBI_PATH = DATA_DIR / "tbi_age.csv"


# ==========================================
# 2. FONCTIONS GENERALES
# ==========================================

def supprimer_doublons(df):
    """Supprime les lignes en double."""

    return df.drop_duplicates().copy()


def verifier_qualite(df):
    """Retourne un résumé de la qualité des données."""

    rapport = pd.DataFrame({
        "type": df.dtypes,
        "valeurs_manquantes": df.isna().sum(),
        "pourcentage_manquant": df.isna().mean() * 100,
        "valeurs_uniques": df.nunique(),
        "doublons": [df.duplicated().sum()] * len(df.columns)
    })

    return rapport


def gerer_valeurs_manquantes(df, colonnes=None, methode="drop"):
    """Gère les valeurs manquantes selon une méthode choisie."""

    resultat = df.copy()

    if colonnes is None:
        colonnes = resultat.columns.tolist()

    for colonne in colonnes:

        if colonne not in resultat.columns:
            raise ValueError(f"Colonne inconnue : {colonne}")

        if methode == "drop":

            resultat = resultat.dropna(subset=[colonne])

        elif methode == "mean":

            if pd.api.types.is_numeric_dtype(resultat[colonne]):
                moyenne = resultat[colonne].mean()
                resultat[colonne] = resultat[colonne].fillna(moyenne)

        elif methode == "median":

            if pd.api.types.is_numeric_dtype(resultat[colonne]):
                mediane = resultat[colonne].median()
                resultat[colonne] = resultat[colonne].fillna(mediane)

        elif methode == "mode":

            mode = resultat[colonne].mode()

            if not mode.empty:
                resultat[colonne] = resultat[colonne].fillna(mode.iloc[0])

        else:
            raise ValueError("Méthode non reconnue.")

    return resultat


def detecter_valeurs_invalides(df, colonnes, seuil=0):
    """Détecte les valeurs inférieures ou égales à un seuil."""

    masque = pd.Series(False, index=df.index)

    for colonne in colonnes:

        if colonne not in df.columns:
            raise ValueError(f"Colonne inconnue : {colonne}")

        masque = masque | (df[colonne] <= seuil)

    return masque


def supprimer_valeurs_invalides(df, colonnes, seuil=0):
    """Supprime les lignes contenant des valeurs invalides."""

    resultat = df.copy()

    masque = detecter_valeurs_invalides(
        resultat,
        colonnes,
        seuil
    )

    resultat = resultat.loc[~masque].copy()

    return resultat


def filtrer_donnees(df, filtres=None, intervalles=None):
    """Filtre les données selon des catégories ou des intervalles."""

    resultat = df.copy()

    # Filtrage catégoriel
    if filtres:

        for colonne, valeur in filtres.items():

            if colonne not in resultat.columns:
                raise ValueError(f"Colonne inconnue : {colonne}")

            if isinstance(valeur, (list, tuple, set)):

                resultat = resultat[
                    resultat[colonne].isin(valeur)
                ]

            else:

                resultat = resultat[
                    resultat[colonne] == valeur
                ]

    # Filtrage numérique
    if intervalles:

        for colonne, limites in intervalles.items():

            if colonne not in resultat.columns:
                raise ValueError(f"Colonne inconnue : {colonne}")

            minimum, maximum = limites

            resultat = resultat[
                resultat[colonne].between(minimum, maximum)
            ]

    return resultat


def detecter_valeurs_aberrantes(df, colonne):
    """Détecte les valeurs aberrantes avec la méthode IQR."""

    if colonne not in df.columns:
        raise ValueError(f"Colonne inconnue : {colonne}")

    if not pd.api.types.is_numeric_dtype(df[colonne]):
        raise TypeError("La colonne doit être numérique.")

    q1 = df[colonne].quantile(0.25)
    q3 = df[colonne].quantile(0.75)

    iqr = q3 - q1

    borne_inferieure = q1 - 1.5 * iqr
    borne_superieure = q3 + 1.5 * iqr

    masque = (
        (df[colonne] < borne_inferieure) |
        (df[colonne] > borne_superieure)
    )

    return df.loc[masque].copy()


def calculer_statistiques_groupees(df, colonnes, variable, methode="mean"):
    """Calcule une statistique selon un ou plusieurs groupes."""

    resultat = df.groupby(
        colonnes,
        observed=True
    )[variable].agg(methode)

    return resultat


# ==========================================
# 3. CLASSE DATASET EXPLORER
# ==========================================

class DatasetExplorer:

    def __init__(self, chemin=DATA_PATH):

        self.chemin = Path(chemin)
        self.df = None

    # Vérifier le chargement du dataset
    def verifier_dataset(self):

        if self.df is None:
            raise ValueError("Veuillez charger un dataset.")

    # Charger les données
    def charger_donnees(self, chemin=None):

        if chemin is not None:
            self.chemin = Path(chemin)

        self.df = pd.read_csv(self.chemin)

        return self.df

    # Informations générales
    def informations(self):

        self.verifier_dataset()

        return self.df.info()

    # Statistiques descriptives
    def statistiques(self):

        self.verifier_dataset()

        return self.df.describe(include="all")

    # Vérifier la qualité des données
    def qualite_donnees(self):

        self.verifier_dataset()

        return verifier_qualite(self.df)

    # Vérifier les valeurs manquantes
    def valeurs_manquantes(self):

        self.verifier_dataset()

        return self.df.isna().sum()

    # Supprimer les doublons
    def nettoyer_doublons(self):

        self.verifier_dataset()

        self.df = supprimer_doublons(self.df)

        return self.df

    # Gérer les valeurs manquantes
    def gerer_valeurs_manquantes(self, colonnes=None, methode="drop"):

        self.verifier_dataset()

        self.df = gerer_valeurs_manquantes(
            self.df,
            colonnes,
            methode
        )

        return self.df

    # Supprimer les valeurs invalides
    def nettoyer_valeurs_invalides(self, colonnes, seuil=0):

        self.verifier_dataset()

        self.df = supprimer_valeurs_invalides(
            self.df,
            colonnes,
            seuil
        )

        return self.df

    # Filtrer les données
    def filtrer(self, filtres=None, intervalles=None):

        self.verifier_dataset()

        return filtrer_donnees(
            self.df,
            filtres,
            intervalles
        )

    # Regrouper les données
    def grouper(self, colonnes, variable, methode="mean"):

        self.verifier_dataset()

        return calculer_statistiques_groupees(
            self.df,
            colonnes,
            variable,
            methode
        )

    # Détecter les valeurs aberrantes
    def valeurs_aberrantes(self, colonne):

        self.verifier_dataset()

        return detecter_valeurs_aberrantes(
            self.df,
            colonne
        )

    # Préparer les données
    def preparer_donnees(self):

        self.verifier_dataset()

        self.nettoyer_doublons()

        return self.df
