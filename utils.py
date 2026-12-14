
from typing import Optional, Union, Any
from pathlib import Path
import pandas as pd
import numpy as np


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "datas"

DATA_PATH = DATA_DIR / "diamonds.csv"
TBI_PATH = DATA_DIR / "tbi_age.csv"
IRIS_PATH = DATA_DIR / "iris.csv"


# ==========================================
# 2. FONCTIONS GENERALES
# ==========================================

def supprimer_doublons(df: pd.DataFrame) -> pd.DataFrame:
    """Supprime les lignes en double."""
    return df.drop_duplicates().copy()


def verifier_qualite(df: pd.DataFrame) -> pd.DataFrame:
    """Retourne un résumé de la qualité des données."""

    rapport = pd.DataFrame({
        "type": df.dtypes,
        "valeurs_manquantes": df.isna().sum(),
        "pourcentage_manquant": df.isna().mean() * 100,
        "valeurs_uniques": df.nunique(),
        "doublons": [df.duplicated().sum()] * len(df.columns)
    })

    return rapport


def supprimer_valeur_specifique(
    df: pd.DataFrame,
    colonne: str,
    valeur: Any
) -> pd.DataFrame:

    return df[df[colonne] != valeur].copy()


def gerer_valeurs_manquantes(
    df: pd.DataFrame,
    colonnes: Optional[list[str]] = None,
    methode: str = "drop"
) -> pd.DataFrame:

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
                resultat[colonne] = resultat[colonne].fillna(
                    resultat[colonne].mean()
                )

        elif methode == "median":
            if pd.api.types.is_numeric_dtype(resultat[colonne]):
                resultat[colonne] = resultat[colonne].fillna(
                    resultat[colonne].median()
                )

        elif methode == "mode":
            mode = resultat[colonne].mode()

            if not mode.empty:
                resultat[colonne] = resultat[colonne].fillna(mode.iloc[0])

        else:
            raise ValueError("Méthode non reconnue.")

    return resultat


def detecter_valeurs_invalides(
    df: pd.DataFrame,
    colonnes: list[str],
    seuil: float = 0
) -> pd.Series:

    masque = pd.Series(False, index=df.index)

    for colonne in colonnes:
        if colonne not in df.columns:
            raise ValueError(f"Colonne inconnue : {colonne}")

        masque = masque | (df[colonne] <= seuil)

    return masque


def supprimer_valeurs_invalides(
    df: pd.DataFrame,
    colonnes: list[str],
    seuil: float = 0
) -> pd.DataFrame:

    masque = detecter_valeurs_invalides(df, colonnes, seuil)

    return df.loc[~masque].copy()


def filtrer_donnees(
    df: pd.DataFrame,
    filtres: Optional[dict[str, Any]] = None,
    intervalles: Optional[dict[str, tuple[float, float]]] = None
) -> pd.DataFrame:

    resultat = df.copy()

    if filtres:
        for colonne, valeur in filtres.items():

            if isinstance(valeur, (list, tuple, set)):
                resultat = resultat[resultat[colonne].isin(valeur)]
            else:
                resultat = resultat[resultat[colonne] == valeur]

    if intervalles:
        for colonne, limites in intervalles.items():
            minimum, maximum = limites
            resultat = resultat[
                resultat[colonne].between(minimum, maximum)
            ]

    return resultat


def detecter_valeurs_aberrantes(
    df: pd.DataFrame,
    colonne: str
) -> pd.DataFrame:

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


def calculer_statistiques_groupees(
    df: pd.DataFrame,
    colonnes: Union[str, list[str]],
    variable: str,
    methode: str = "mean"
) -> pd.Series:

    return df.groupby(
        colonnes,
        observed=True
    )[variable].agg(methode)


def creer_sous_tableau(
    df: pd.DataFrame,
    colonne: str,
    valeurs: Union[Any, list, tuple, set]
) -> pd.DataFrame:

    if not isinstance(valeurs, (list, tuple, set)):
        valeurs = [valeurs]

    return df[df[colonne].isin(valeurs)].copy()


def fusionner_sous_tableaux(
    tableaux: list[pd.DataFrame],
    colonne: str,
    variable: str,
    noms: Optional[list[str]] = None
) -> pd.DataFrame:

    if noms is None:
        noms = [f"Groupe {i+1}" for i in range(len(tableaux))]

    resultats = []

    for df, nom in zip(tableaux, noms):

        groupe = (
            df.groupby(colonne, as_index=False)[variable]
            .sum()
        )

        groupe["Groupe"] = nom

        resultats.append(groupe)

    return pd.concat(resultats, ignore_index=True)


def calculer_comparaison_taux(
    df: pd.DataFrame,
    colonne_age: str,
    colonne_type: str,
    colonne_taux: str
) -> pd.DataFrame:

    return df.groupby(
        [colonne_age, colonne_type]
    )[colonne_taux].mean().reset_index()


# ==========================================
# 3. CLASSE DATASET EXPLORER
# ==========================================


class DatasetExplorer:

    def __init__(self, chemin: Union[str, Path] = DATA_PATH) -> None:
        self.chemin: Path = Path(chemin)
        self.df: Optional[pd.DataFrame] = None

    def verifier_dataset(self) -> None:
        if self.df is None:
            raise ValueError("Veuillez charger un dataset.")

    def charger_donnees(
        self,
        chemin: Optional[Union[str, Path]] = None
    ) -> pd.DataFrame:

        if chemin is not None:
            self.chemin = Path(chemin)

        self.df = pd.read_csv(self.chemin)
        return self.df

    def informations(self) -> None:
        self.verifier_dataset()
        self.df.info()

    def statistiques(self) -> pd.DataFrame:
        self.verifier_dataset()
        return self.df.describe(include="all")

    def qualite_donnees(self) -> pd.DataFrame:
        self.verifier_dataset()
        return verifier_qualite(self.df)

    def valeurs_manquantes(self) -> pd.Series:
        self.verifier_dataset()
        return self.df.isna().sum()

    def nettoyer_doublons(self) -> pd.DataFrame:
        self.verifier_dataset()
        self.df = supprimer_doublons(self.df)
        return self.df

    def gerer_valeurs_manquantes(
        self,
        colonnes: Optional[list[str]] = None,
        methode: str = "drop"
    ) -> pd.DataFrame:

        self.verifier_dataset()

        self.df = gerer_valeurs_manquantes(
            self.df, colonnes, methode
        )

        return self.df

    def nettoyer_valeurs_invalides(
        self,
        colonnes: list[str],
        seuil: float = 0
    ) -> pd.DataFrame:

        self.verifier_dataset()

        self.df = supprimer_valeurs_invalides(
            self.df, colonnes, seuil
        )

        return self.df

    def supprimer_valeur(
        self,
        colonne: str,
        valeur: Any
    ) -> pd.DataFrame:

        self.verifier_dataset()

        self.df = supprimer_valeur_specifique(
            self.df, colonne, valeur
        )

        return self.df

    def filtrer(
        self,
        filtres: Optional[dict[str, Any]] = None,
        intervalles: Optional[dict[str, tuple[float, float]]] = None
    ) -> pd.DataFrame:

        self.verifier_dataset()

        return filtrer_donnees(
            self.df, filtres, intervalles
        )

    def grouper(
        self,
        colonnes: Union[str, list[str]],
        variable: str,
        methode: str = "mean"
    ) -> pd.Series:

        self.verifier_dataset()

        return calculer_statistiques_groupees(
            self.df, colonnes, variable, methode
        )

    def valeurs_aberrantes(self, colonne: str) -> pd.DataFrame:
        self.verifier_dataset()
        return detecter_valeurs_aberrantes(self.df, colonne)

    def preparer_donnees(self) -> pd.DataFrame:
        self.verifier_dataset()
        self.nettoyer_doublons()
        return self.df

    def sous_tableau(
        self,
        colonne: str,
        valeurs: Union[Any, list, tuple, set]
    ) -> pd.DataFrame:

        self.verifier_dataset()

        return creer_sous_tableau(
            self.df, colonne, valeurs
        )

    def fusionner(
        self,
        tableaux: list[pd.DataFrame],
        colonne: str,
        variable: str,
        noms: Optional[list[str]] = None
    ) -> pd.DataFrame:

        self.verifier_dataset()

        return fusionner_sous_tableaux(
            tableaux, colonne, variable, noms
        )

    def comparer_taux(
        self,
        colonne_age: str,
        colonne_type: str,
        colonne_taux: str
    ) -> pd.DataFrame:

        self.verifier_dataset()

        return calculer_comparaison_taux(
            self.df,
            colonne_age,
            colonne_type,
            colonne_taux
        )
