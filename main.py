from classe import Cycliste,Deplacement, Parcours
from route import Route
from méthode import newton,my_f,my_df
from Graphique import graphique_temps_puissance, graphique_puissance_temps, graphique_route


##Vérification de la validité du simulateur
Gui = Cycliste(438,0,40,0.975,70.8,0.3) 
Alpe_D_huez = Parcours(13700,8.12,3,0,1.104,0.004) ## coefficient sur bitume
deplacement_1 = Deplacement(Gui,Alpe_D_huez)
deplacement_1.Temps(afficher=True)

##Vérification de la méthode de Newton
print(newton(my_f, my_df, 450, deplacement_1))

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
