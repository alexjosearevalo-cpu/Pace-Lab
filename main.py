from classe import Cycliste,Deplacement, Parcours
from route import Route
from méthode import newton,my_f,my_df



##Vérification de la validité du simulateur
Gui = Cycliste(438,0,40,0.975,70.8,0.3) ## coefficient sur bitume
Alpe_D_huez = Parcours(13700,8.12,3,0,1.104,0.004)
deplacement_1 = Deplacement(Gui,Alpe_D_huez)
deplacement_1.Temps()

##Vérification de la méthode de Newton
print(newton(my_f(450, deplacement_1), my_df(450,deplacement_1), 450))
