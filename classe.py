"""
Création des différentes classes nécéssaire pour le projet.
"""
g=9.81
import math as m 
##création du parcours

class Parcours :
    def __init__ (self, distance, pente, vent, angle_v, p_air, resi_mvt): 
        self.distance = distance ## longueur de la section
        self.pente = pente ## pente constante de la section
        self.vent = vent/3.6 ## vent constant soufflant sur la section en km/h
        self.angle_v = angle_v ## angle par rapport au cycliste avec 0 = avant 
        self.p_air= p_air ## densite de l'air 
        self.resi_mvt = resi_mvt ## coefficient de résistance au mouvement
##création du cycliste

class Cycliste :
    def __init__ (self, puissance, position, vitesse, rendement, masse,CdA ):
        self.puissance= puissance
        self.position = position
        self.vitesse= vitesse/3.6 ##vitesse donne en km/h 
        self.rendement = rendement ## coefficient de rendement 
        self.masse= masse
        self.CdA= CdA ##coefficient aerodinamique 
 ##Calcul de l'accélération et du temps en tout point       

class Deplacement : 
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
    def Temps(self,dt=0.01,remettre=True,afficher=False): ##calcul du temps avec Euler
        position = 0
        temps = 0
        v0 = self.Cycliste.vitesse
        while position <= self.Parcours.distance :
            self.Cycliste.vitesse = self.Cycliste.vitesse + self.acceleration()*dt
            position = position + self.Cycliste.vitesse*dt
            temps = temps + dt
        if afficher :
            print("Force motrice :", self.F_motrice(), "N")
            print("Force gravité :", self.F_gravite(), "N")
            print("Force résistance :", self.F_resi_mvt(), "N")
            print("Force aérodynamique :", self.F_air(), "N")
            print("Accélération :", self.acceleration(), "m/s²")
            print("Le temps pour parcourir",self.Parcours.distance,"m sur une pente de",self.Parcours.pente,"% est de",temps,"s.")
        if remettre :
            self.Cycliste.vitesse = v0
        return temps 

class Route : ##route complète avec plusieurs sections
    def __init__ (self, sections):
        self.sections = sections ## liste d'objets Parcours

    def distance_totale(self):
        total = 0
        for section in self.sections :
            total += section.distance ## on additionne les longueurs
        return total

    def temps_total(self, cycliste, puissances, dt=0.01):
        """Enchaîne les sections (la vitesse de fin de l'une est la vitesse de départ
        de la suivante). Renvoie le temps total (s) et l'énergie dépensée (J)."""
        total = 0
        energie = 0
        for section, P in zip(self.sections, puissances) :
            cycliste.puissance = P ## puissance de CETTE section
            dep = Deplacement(cycliste, section)
            t = dep.Temps(dt, remettre=False) ## temps de la section
            total += t
            energie += P*t ## travail = puissance x temps
        return total, energie
