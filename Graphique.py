"""
Fichier de création des graphiques
"""

##Création du graphique du temps en fonction de la puissance
import matplotlib.pyplot as plt
from classe import Deplacement, Cycliste
def graphique_temps_puissance(Deplacement, Cycliste):
    puissances = []
    temps = []
    vitesse_initiale = Cycliste.vitesse
    for P in range(100, 501, 10):
        Cycliste.puissance = P   # Modification de la puissance
        Cycliste.vitesse = vitesse_initiale # Réinitialisation de la vitesse
        # Lancement de la simulation
        t = Deplacement.Temps()
        # Enregistrement des résultats
        puissances.append(P)
        temps.append(t)
    # Création du graphique
    plt.plot(puissances, temps, marker="o")
    plt.xlabel("Puissance (W)")
    plt.ylabel("Temps (s)")
    plt.title("Temps en fonction de la puissance")
    plt.grid()
    plt.show()
    return puissances, temps

##Création du graphique de la puissance en fonction du temps
from méthode import newton
from méthode import my_f, my_df,t_cible

def graphique_puissance_temps (deplacement, cycliste): 
    puissances = []
    temps = []
    puissance_newton, iteration = newton(my_f, my_df, 450, deplacement)
    print("Puissance Newton :", puissance_newton)
    for P in range(250, 501, 10):
        cycliste.puissance = P   # Modification de la puissance
  
## Lancement de la simulation
        t = deplacement.Temps()
        puissances.append(P)
        temps.append(t)
  
## Création du graphique
    plt.plot(temps, puissances, marker="o")
    plt.ylabel("Puissance (W)")
    plt.xlabel("Temps (s)")
    plt.axvline(t_cible, color="red", linestyle="--", label="Temps cible") # ajout du temps cible
    plt.title("Puissances en fonction du temps")
    plt.scatter(t_cible, puissance_newton, color="red", label="Solution Newton", s = 100,zorder= 5)
    plt.grid()
    plt.show()
     
    return puissances, temps

##Schéma du dénivelé du parcours
def graphique_route(Route):
    longueur = [0]
    cote = [0]
    distance_cumule = 0
    altitude_cumule = 0
    for section in Route.sections:
        distance = section.distance
        pente = section.pente
        distance_cumule += distance
        longueur.append(distance_cumule)
        altitude = distance*pente /100
        altitude_cumule += altitude
        cote.append(altitude_cumule)
##Création du graphique   
    plt.plot(longueur, cote)
    plt.xlabel("distance m")
    plt.ylabel("altitude en m")
    plt.title("Schéma du parcours")
    plt.grid()
    plt.show()
    return Route

##Graphique des données réelles du fichier .fit (altitude et puissance le long de la sortie)
def graphique_donnees_fit(donnees):
    distance_km = []
    for d in donnees["distance"]:
        distance_km.append(d/1000)
    plt.subplot(2, 1, 1)
    plt.plot(distance_km, donnees["altitude"])
    plt.ylabel("altitude (m)")
    plt.title("Données réelles du fichier .fit")
    plt.grid()
    plt.subplot(2, 1, 2)
    plt.plot(distance_km, donnees["puissance"], linewidth=0.5)
    plt.xlabel("distance (km)")
    plt.ylabel("puissance (W)")
    plt.grid()
    plt.show()

##Comparaison du temps mesuré et du temps prédit pour chaque kilomètre
def graphique_comparaison_km(route, cycliste, puissances, temps_mesures):
    temps_predits = []
    for section, P in zip(route.sections, puissances):
        cycliste.puissance = P   ## puissance mesurée sur ce km
        dep = Deplacement(cycliste, section)
        temps_predits.append(dep.Temps(0.1, remettre=False))   ## la vitesse passe au km suivant
    km = list(range(1, len(temps_mesures) + 1))
    plt.plot(km, temps_mesures, marker="o", label="temps mesuré")
    plt.plot(km, temps_predits, marker="o", label="temps prédit")
    plt.xlabel("kilomètre")
    plt.ylabel("temps sur le km (s)")
    plt.title("Temps mesuré et temps prédit pour chaque km")
    plt.legend()
    plt.grid()
    plt.show()
    return temps_predits

##Comparaison de la stratégie réelle et d'une stratégie P_i = P0 + k*pente_i
def graphique_strategie(route, puissances_reelles, puissances_optimisees):
    km = list(range(1, len(route.sections) + 1))
    plt.plot(km, puissances_reelles, marker="o", label="puissance réelle")
    plt.plot(km, puissances_optimisees, marker="o", label="stratégie P0 + k*pente")
    plt.xlabel("kilomètre")
    plt.ylabel("puissance moyenne sur le km (W)")
    plt.title("Stratégie réelle et stratégie optimisée")
    plt.legend()
    plt.grid()
    plt.show()
