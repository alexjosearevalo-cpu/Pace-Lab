# création des méthodes
import Deplacement, Cycliste from Class

# fonction pour trouver le temps

def temps(P,Deplacement, Cycliste):    
    Cycliste.puissance = P                   ## on change la puissance du cycliste
    return Deplacement.Temps()    ## on lance la simulation et on renvoie le temps

# méthode de Newton pour trouver la puissance 

def newton(f, df, P, precision = 0.1):
   for iterations in range(1, 30):
      dP = f(P) / df(P)
      P = P - dP
      if abs(dP) < precision:
          return P, iterations
def my_f(P):  return temps(P) - t_cible
def my_df(P): return  (temps(P + h) - temps(P))/ h
