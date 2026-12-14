"""
Parcours composé de plusieurs sections, et stratégie de puissance.
"""
from classe import Deplacement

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

def puissances_pente(route, P0, k):
    """Stratégie de l'énoncé : P_i = P0 + k * pente_i (pente en %, k en W/%)."""
    puissances = []
    for section in route.sections :
        P = max(P0 + k*section.pente, 0) ## pas de puissance négative
        puissances.append(P)
    return puissances
