from utils import DatasetExplorer

# Créer l'objet
explorer = DatasetExplorer()

# Charger les données
df = explorer.charger_donnees()

# Informations générales
explorer.informations()

# Statistiques descriptives
print(explorer.statistiques())

# Valeurs manquantes
print(explorer.verifier_valeurs_manquantes())

# Nettoyage
df_clean = explorer.preparer_donnees()

# Regroupement par qualité de taille
resultat = explorer.grouper_donnees(
    colonnes="cut",
    variable="price",
    methode="mean"
)

print(resultat)

