import matplotlib.pyplot as plt
import math as m
## création d'un parcourt test
g=9.81 
class Parcours :
    def __init__ (self, distance, pente, vent, angle_v,p_air, resi_mvt):
        self.distance = distance ## longueur de la section
        self.pente = pente ## pente constante de la section
        self.vent = vent/3.6 ## vent constant soufflant sur la section en km/h
        self.angle_v = angle_v ## angle par rapport au cycliste avec 0 = avant 
        self.p_air= p_air ## densite de l'air 
        self.resi_mvt = resi_mvt ## coefficient de résistance au movement 

##création du cycliste
class Cycliste :
    def __init__ (self, puissance, position, vitesse, rendement,masse,CdA ):
        self.puissance= puissance
        self.position = position
        self.vitesse= vitesse/3.6 ##vitesse donne en km/h
        self.rendement = rendement ## coefficient de rendement 
        self.masse= masse
        self.CdA= CdA ##coefficient aerodinamique 
        
class Deplacement : ##mouvement du cycliste
    def __init__ (self,Cycliste,Parcours):
              self.Cycliste = Cycliste
              self.Parcours = Parcours
    
    def F_motrice(self) : ## quantité de force pour avancer
        force_motrice = (self.Cycliste.puissance * self.Cycliste.rendement)/self.Cycliste.vitesse
        return force_motrice
    def F_gravite(self): ## force généré par la grvité sur le cycliste
        force_gravite = - self.Cycliste.masse*g * m.sin(m.atan(self.Parcours.pente/100))
        return force_gravite
    def F_resi_mvt(self):##force de la route empéchant d'avancer
        force_resi = - self.Parcours.resi_mvt * self.Cycliste. masse * g * m.cos(m.atan(self.Parcours.pente/100))
        return force_resi
    def F_air(self):## frottemment de l'air
        force_air = -1/2 * self.Parcours.p_air * self.Cycliste.CdA * (self.Cycliste.vitesse + self.Parcours.vent* m.cos(self.Parcours.angle_v))* abs(self.Cycliste.vitesse + self.Parcours.vent* m.cos(self.Parcours.angle_v))
        
        return force_air
    def acceleration(self): ## acceleration totale
        acceleration = (1/self.Cycliste.masse)*(self.F_motrice() + self.F_gravite() + self.F_resi_mvt()+ self.F_air())
        return acceleration
    def Temps(self,dt=0.01,remettre=True): ##calcul du temps avec Euler
        position = 0
        temps = 0
        v0 = self.Cycliste.vitesse
        while position < self.Parcours.distance :
            self.Cycliste.vitesse = self.Cycliste.vitesse + self.acceleration()*dt
            position = position + self.Cycliste.vitesse*dt
            temps = temps + dt
        print("Force motrice :", self.F_motrice(), "N")
        print("Force gravité :", self.F_gravite(), "N")
        print("Force résistance :", self.F_resi_mvt(), "N")
        print("Force aérodynamique :", self.F_air(), "N")
        print("Accélération :", self.acceleration(), "m/s²")
        print("Le temps pour parcourir",self.Parcours.distance,"m sur une pente de",self.Parcours.pente,"% est de",temps,"s.")
        if remettre :
            self.Cycliste.vitesse = v0 ##
        return temps 
Gui = Cycliste(438,0,40,0.975,70.8,0.3) 
Alpe_D_huez = Parcours(13700,8.12,3,0,1.104,0.004) ## coefficient sur bitume
deplacement_1 = Deplacement(Gui,Alpe_D_huez)
deplacement_1.Temps()
def graphique_temps_puissance(deplacement, cycliste):
    puissances = []
    temps = []
    vitesse_initiale = cycliste.vitesse
    for P in range(100, 501, 10):
        cycliste.puissance = P   # Modification de la puissance
        cycliste.vitesse = vitesse_initiale # Réinitialisation de la vitesse
        # Lancement de la simulation
        t = deplacement.Temps()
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
graphique_temps_puissance(deplacement_1, Gui)
## Calcul de la puissance a partir du temps
def temps(P):
    Gui.puissance = P                   ## on change la puissance du cycliste
    return deplacement_1.Temps()    ## on lance la simulation et on renvoie le temps
t_cible=2159
h=0.01
def newton(f, df, P, precision = 0.1):
   for iterations in range(1, 30):
      dP = f(P) / df(P)
      P = P - dP
      if abs(dP) < precision:
          return P, iterations
def my_f(P):  return temps(P) - t_cible
def my_df(P): return  (temps(P + h) - temps(P))/ h
print(newton(my_f, my_df, 450))
def graphique_puissance_temps (deplacement, cycliste): 
    puissances = []
    temps = []
    puissance_newton, iteration = newton(my_f, my_df, 450)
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
graphique_puissance_temps(deplacement_1, Gui)

class Route : ##route complete avec plusieurs sections 
    def __init__ (self, sections):
        self.sections = sections
    def distance_totale(self):
        total = 0
        for section in self.sections :
            total += section.distance #calculer la distance totale 
        return total
    def temps_total(self, cycliste, puissances):
        total = 0
        energie = 0
        for section, P in zip(self.sections, puissances) :
            cycliste.puissance = P                 ## puissance de CETTE section
            dep = Deplacement(cycliste, section)
            t = dep.Temps(remettre=False)          ## temps de la section
            total += t
            energie += P*t                         ## travail = puissance x temps
        return total, energie

def puissances_pente(route, P0, k):
    puissances = []
    for section in route.sections :
        P = max(P0 + k*section.pente, 0)       ## pas de puissance negative
        puissances.append(P)
    return puissances
## test avec un parcours fictive
plat_1 = Parcours(2000, 0, 0, 0, 1.2, 0.004)
monte_1 = Parcours(3000, 6, 0, 0, 1.2, 0.004)
descente_1 = Parcours(2000, -5, 0, 0, 1.2, 0.004)
ma_route = Route([plat_1, monte_1, descente_1])

print("Distance :", ma_route.distance_totale(), "m")
for k in [0, 10, 20] :
    Gui.vitesse = 40/3.6                        ## on repart a 40 km/h
    P = puissances_pente(ma_route, 300, k)
    t, W = ma_route.temps_total(Gui, P)
    print("k =", k, "-> puissances", P, ": temps", round(t, 1), "s, énergie", round(W/1000, 1), "kJ")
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
graphique_route(ma_route)
