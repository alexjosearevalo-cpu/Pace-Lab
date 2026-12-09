from classe import Deplacement, Cycliste
## Création du parcours
class Route : ##route complete avec plusieurs sections 
    def __init__ (self, sections):
        self.sections = sections
    def distance_totale(self):
        total = 0
        for section in self.sections :
            total += section.distance #calculer la distance totale 
        return total
    def temps_total(self, Cycliste, puissances):
        total = 0
        energie = 0
        for section, P in zip(self.sections, puissances) :
            Cycliste.puissance = P                 ## puissance de CETTE section
            dep = Deplacement(Cycliste, section)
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
