# Pace-Lab
Projet informatique et methodes mathematiques Lphys1202

## Lancer le projet
```
python main.py
````
Il faut lancer tout les fichiers sauf main puis sélectionner les apports des différents fichiers et enfin les groupes de lignes voulues dans main. 

Il faut la bibliothèque `matplotlib`. La bibliothèque `fitparse` (licence MIT) est déjà incluse dans le dossier `fitparse/` : aucune installation nécessaire. La bibliothèque `math`. 

## Fichiers
- `classe.py` : classes `Parcours`, `Cycliste`, `Deplacement` (forces et méthode d'Euler)
- `méthode.py` : problème inverse (méthode de Newton)
- `route.py` : classe `Route` (plusieurs sections) et stratégie `puissances_pente`
- `donnees_fit.py` : lecture du fichier .fit et découpage en tranches de 1 km
- `Graphique.py` : graphiques
- `main.py` : programme principal
- `23675768269_ACTIVITY.fit` : sortie réelle utilisée pour la validation
