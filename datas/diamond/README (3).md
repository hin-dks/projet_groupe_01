# Analyse du prix des diamants

## Objectif

Étudier comment le poids en carats (`carat`), la taille (`cut`), la couleur (`color`) et la pureté (`clarity`) influencent le prix des diamants (`price`), à l'aide de filtrages avancés Pandas et de graphiques Seaborn/Matplotlib (*scatter plots*, *box plots*).

## Jeu de données

- **Fichier :** `diamonds.csv`
- **Dimensions :** 53 940 lignes × 10 colonnes

| Colonne | Type | Description |
| :--- | :--- | :--- |
| `carat` | `float` | Poids du diamant en carats (1 carat = 0,2 g) |
| `cut` | `str` | Qualité de la taille, du moins bon au meilleur : `Fair`, `Good`, `Very Good`, `Premium`, `Ideal` |
| `color` | `str` | Couleur du diamant, de `J` (la moins pure/plus teintée) à `D` (la plus pure/incolore) |
| `clarity` | `str` | Indice de pureté, de `I1` (inclusions visibles) à `IF` (pur à la loupe) : `I1`, `SI2`, `SI1`, `VS2`, `VS1`, `VVS2`, `VVS1`, `IF` |
| `depth_pct` | `float` | Profondeur totale en pourcentage : `2 * depth_mm / (length_mm + width_mm)` |
| `table_pct` | `float` | Largeur de la facette supérieure (« table ») en % de la largeur maximale |
| `price` | `int` | Prix du diamant en dollars USD |
| `length_mm` | `float` | Longueur du diamant en millimètres |
| `width_mm` | `float` | Largeur du diamant en millimètres |
| `depth_mm` | `float` | Profondeur (hauteur) du diamant en millimètres |

## Posture de Data Scientist & Exploration libre

Vous êtes dans la peau d'un(e) **Data Scientist**. Il n'y a **ni bonne ni mauvaise réponse** : vous êtes libre d'explorer ce jeu de données comme vous le souhaitez pour en extraire des *insights* pertinents (statistiques descriptives, regroupements `groupby`, corrélations, visualisations).

## Architecture logicielle & Livrables attendus

1. **Module réutilisable (`utils.py`) :**
   - Définissez des **constantes** utiles (chemins, ordres des catégories `cut`, `color`, `clarity`, seuils).
   - Écrivez des **fonctions générales** réutilisables (nettoyage, détection de valeurs aberrantes comme `length_mm == 0`, calcul du prix au carat, filtrage, jointures/`merge` si pertinent).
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

- La relation entre `carat` et `price` est-elle linéaire ?
- Pourquoi certaines qualités de taille (`cut`) « Ideal » semblent-elles parfois moins chères en moyenne que des tailles « Fair » ? (Indice : regardez le `carat` !)
- Y a-t-il des dimensions (`length_mm`, `width_mm`, `depth_mm`) nulles ou incohérentes dans le fichier ?
