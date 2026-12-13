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
  
# Lancement de la simulation
        t = deplacement.Temps()
 
# Enregistrement des résultats
        puissances.append(P)
        temps.append(t)
  
# Création du graphique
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
#création du graphique   
    plt.plot(longueur, cote)
    plt.xlabel("distance m")
    plt.ylabel("altitude en m")
    plt.title("Schéma du parcours")
    plt.grid()
    plt.show()
    return Route
