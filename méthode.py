# création des méthodes
from classe import Deplacement , Cycliste , Parcours

# fonction pour trouver le temps

def temps(P, Deplacement):    
    Deplacement.Cycliste.puissance = P                   ## on change la puissance du cycliste
    return Deplacement.Temps()    ## on lance la simulation et on renvoie le temps

# méthode de Newton pour trouver la puissance 

def newton(f, df, P, deplacement, precision = 0.1):
   for iterations in range(1, 30):
      dP = f(P, deplacement) / df(P, deplacement)
      P = P - dP
      if abs(dP) < precision:
          return P, iterations

h = 0.01
t_cible = 2159 # temps du simulateur avec une puissance de 438 W
def my_f(P, Deplacement):  
    return temps(P, Deplacement) - t_cible
def my_df(P, Deplacement): 
    return  (temps(P + h, Deplacement) - temps(P, Deplacement))/ h
