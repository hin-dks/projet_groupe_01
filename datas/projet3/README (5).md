# Analyse multivariée des fleurs d'Iris

## Objectif

Analyser les dimensions des sépales (`sepal_length`, `sepal_width`) et des pétales (`petal_length`, `petal_width`) à travers trois espèces d'iris (`species`), à l'aide de statistiques descriptives et de graphiques multivariés.

## Jeu de données

- **Fichier :** `iris.csv`
- **Dimensions :** 150 lignes × 5 colonnes

| Colonne | Type | Description |
| :--- | :--- | :--- |
| `sepal_length` | `float` | Longueur du sépale en centimètres |
| `sepal_width` | `float` | Largeur du sépale en centimètres |
| `petal_length` | `float` | Longueur du pétale en centimètres |
| `petal_width` | `float` | Largeur du pétale en centimètres |
| `species` | `str` | Espèce d'iris (`setosa`, `versicolor`, `virginica`) |

## Posture de Data Scientist & Exploration libre

Vous êtes dans la peau d'un(e) **Data Scientist**. Il n'y a **ni bonne ni mauvaise réponse** : vous êtes libre d'explorer ce jeu de données comme vous le souhaitez pour en extraire des *insights* pertinents (statistiques descriptives, regroupements `groupby`, matrices de corrélation, visualisations).

## Architecture logicielle & Livrables attendus

1. **Module réutilisable (`utils.py`) :**
   - Définissez des **constantes** utiles (chemins, colonnes de mesures, espèces).
   - Écrivez des **fonctions générales** réutilisables (nettoyage, calcul de ratios ou de surfaces approximatives, standardisation, filtrage, jointures/`merge` si pertinent).
   - Implémentez une classe **`DatasetExplorer`** qui encapsule le chargement du CSV, les statistiques descriptives, les regroupements (`groupby`) et la préparation des données.
   - *Astuce : concevez `utils.py` pour qu'il soit réutilisable sur d'autres projets.*

2. **Notebook Jupyter (`notebook.ipynb`) :**
   - **Importez** votre module `utils` et instanciez `DatasetExplorer`.
   - Gardez un notebook **propre et lisible** : il ne doit contenir que les appels à vos outils, vos **observations rédigées** (cellules Markdown) et vos **graphiques** (Matplotlib / Seaborn).
   - *Plusieurs projets peuvent être regroupés dans un même notebook grâce à `utils.py`.*

3. **Tests unitaires (`test_utils.py`) :**
   - Écrivez une suite de tests avec `pytest` pour valider vos fonctions et les méthodes de `DatasetExplorer` (gestion des `NaN`, résultats d'agrégation, types de retour, cas limites comme un `DataFrame` vide ou une colonne manquante).

4. **Bonnes pratiques :**
   - Code clair, conforme à la PEP 8, avec *docstrings* et *type hints*.
   - Structure Git propre avec des messages de commit explicites.

## Pistes d'exploration (exemples)

- Quelles variables permettent le mieux de séparer visuellement les trois espèces ?
- Quelle espèce est la plus facilement identifiable et lesquelles se chevauchent partiellement ?
- Quelles paires de variables présentent la corrélation la plus forte (globalement et par espèce) ?
