from classe import Cycliste,Deplacement, Parcours
from route import Route
from méthode import newton,my_f,my_df
from donnees_fit import lire_fit, decouper_par_km
from Graphique import graphique_temps_puissance, graphique_puissance_temps, graphique_route
from donnees_fit import lire_poids
from route import puissances_pente


##Vérification de la validité du simulateur
Gui = Cycliste(438,0,40,0.975,70.8,0.3) 
Alpe_D_huez = Parcours(13700,8.12,3,0,1.104,0.004) ## coefficient sur bitume
deplacement_1 = Deplacement(Gui,Alpe_D_huez)
deplacement_1.Temps(afficher=True)

##Vérification de la méthode de Newton
print(newton(my_f, my_df, 450, deplacement_1))
##Données réelles
donnees = lire_fit("23675768269_ACTIVITY.fit")
sections, puissances_reelles, temps_mesures = decouper_par_km(donnees)
route_reelle = Route(sections)
cycliste_reel = Cycliste(200, 0, 20, 0.975, 78, 0.3)   ## masse 78 kg = hypothèse
## données du cycliste lues dans le fichier .fit
cycliste_reel.masse = lire_poids("23675768269_ACTIVITY.fit") + 8   ## poids du profil Garmin + 8 kg de vélo (hypothèse)
cycliste_reel.vitesse = donnees["vitesse"][0]   ## vitesse au premier point (déjà en m/s)
v_depart = cycliste_reel.vitesse
t_predit, energie = route_reelle.temps_total(cycliste_reel, puissances_reelles)
print("Temps mesuré :", sum(temps_mesures), "s / temps prédit :", t_predit, "s")
## temps mesuré sans les arrêts (le simulateur ne s'arrête jamais)
temps_mouvement = 0
for q in range(len(donnees["temps"]) - 1):
    dt = donnees["temps"][q+1] - donnees["temps"][q]
    if donnees["vitesse"][q] > 0.5 and dt < 10 and donnees["distance"][q] < len(sections)*1000 :
        temps_mouvement = temps_mouvement + dt
print("Temps mesuré sans les arrêts :", temps_mouvement, "s")

##Optimisation : stratégie P_i = P0 + k*pente_i sur la route réelle, avec la MEME énergie que le cycliste
for k in [0, 5, 10, 15, 20] :
    P0 = sum(puissances_reelles)/len(puissances_reelles)
    for essai in range(5) :   ## on ajuste P0 pour dépenser la même énergie que le cycliste réel
        cycliste_reel.vitesse = v_depart
        t, E = route_reelle.temps_total(cycliste_reel, puissances_pente(route_reelle, P0, k), 0.1)
        P0 = P0*energie/E
    print("k =", k, ": P0 =", round(P0), "W, P max =", round(max(puissances_pente(route_reelle, P0, k))), "W, temps =", round(t), "s, gain =", round(t_predit - t), "s")
##Création du graphique temps en fonction de la puissance
graphique_temps_puissance(deplacement_1,Gui)

## Création du graphique puissance en fonction du temps 
graphique_puissance_temps(deplacement_1,Gui)

##Visualisation du parcours
Cote_1 = Parcours(2000,5,0,0,1.104,0.004)
Plat_1 = Parcours(330,0,3,30,1.104,0.004)
Cote_2 = Parcours(1050,3,10,90,1.104,0.004)
Descente_1 = Parcours(4003,-4,15,0,1.104,0.004)
route_1 = Route([Cote_1,Plat_1,Cote_2,Descente_1])
graphique_route(route_1)

##Profil de la route réelle
graphique_route(route_reelle)
##Graphiques des données réelles
graphique_donnees_fit(donnees)
cycliste_reel.vitesse = v_depart   ## on repart avec la vitesse du premier point
graphique_comparaison_km(route_reelle, cycliste_reel, puissances_reelles, temps_mesures)
## stratégie optimisée : P0 et k = 20 sont ceux du dernier tour de la boucle d'optimisation
graphique_strategie(route_reelle, puissances_reelles, puissances_pente(route_reelle, P0, k))
