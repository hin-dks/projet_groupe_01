# Analyse des traumatismes crâniens par tranche d'âge

## Objectif

Analyser les hospitalisations, passages aux urgences et décès liés aux traumatismes crâniens (`outcome_type`) selon les tranches d'âge (`age_group`) et les mécanismes de blessure (`injury_mechanism`), à partir des effectifs (`estimated_count`) et taux estimés (`rate_per_100k`).

## Jeu de données

- **Fichier :** `tbi_age.csv`
- **Dimensions :** 231 lignes × 5 colonnes

| Colonne | Type | Description |
| :--- | :--- | :--- |
| `age_group` | `str` | Tranche d'âge (ex. `0-4`, `5-14`, `15-24`, ..., `75+`, `Total`) |
| `outcome_type` | `str` | Type d'issue médicale (`Emergency Department Visit`, `Hospitalizations`, `Deaths`) |
| `injury_mechanism` | `str` | Cause / mécanisme du traumatisme (chutes, accidents de la route, agressions, etc.) |
| `estimated_count` | `float` | Nombre annuel estimé de cas (11 valeurs manquantes) |
| `rate_per_100k` | `float` | Taux estimé pour 100 000 habitants (11 valeurs manquantes) |

## Posture de Data Scientist & Exploration libre

Vous êtes dans la peau d'un(e) **Data Scientist**. Il n'y a **ni bonne ni mauvaise réponse** : vous êtes libre d'explorer ce jeu de données comme vous le souhaitez pour en extraire des *insights* pertinents (statistiques descriptives, regroupements `groupby`, comparaisons, visualisations).

## Architecture logicielle & Livrables attendus

1. **Module réutilisable (`utils.py`) :**
   - Définissez des **constantes** utiles (chemins, tranches d'âge ordonnées, types d'issues).
   - Écrivez des **fonctions générales** réutilisables (nettoyage, gestion des valeurs manquantes, exclusion des lignes `Total` pour éviter les doubles comptages, filtrage, jointures/`merge` si pertinent).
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

- Quels mécanismes de blessure (`injury_mechanism`) dominent chez les jeunes enfants comparés aux personnes âgées ?
- Comment évolue le taux pour 100 000 habitants (`rate_per_100k`) par tranche d'âge selon qu'il s'agit de passages aux urgences, d'hospitalisations ou de décès ?
- Comment s'assurer que les lignes `Total` ou `0-17` ne faussent pas vos sommes globales ?
