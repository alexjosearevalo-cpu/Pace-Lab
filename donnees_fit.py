from fitparse import FitFile
from classe import Parcours
def lire_fit(nom_fichier):
    """Lit un fichier .fit et renvoie un dictionnaire de listes (sans points incomplets).
    Le temps est converti en secondes depuis le départ."""
    donnees = {"temps": [], "distance": [], "altitude": [], "vitesse": [], "puissance": []}
    for record in FitFile(nom_fichier).get_messages("record"):
        temps = record.get_value("timestamp")
        distance = record.get_value("distance")
        altitude = record.get_value("enhanced_altitude")
        vitesse = record.get_value("enhanced_speed")
        puissance = record.get_value("power")
        if None in [temps, distance, altitude, vitesse, puissance] : ## une valeur manque
            continue                                                  ## on saute ce point
        donnees["temps"].append(temps)
        donnees["distance"].append(distance)
        donnees["altitude"].append(altitude)
        donnees["vitesse"].append(vitesse)
        donnees["puissance"].append(puissance)
    ## conversion des dates en secondes depuis le premier point
    t0 = donnees["temps"][0]
    donnees["temps"] = [(t - t0).total_seconds() for t in donnees["temps"]]
    return donnees
def decouper_par_km(donnees):
    indices=[0]
    km=1
    for i in range(len(donnees["distance"] )):
        if donnees["distance"][i] >= km*1000 :
            indices.append(i)
            km=km+1
    pentes = []
    temps_mesures = []
    puissances = []
    sections = []
    for n in range(len(indices) - 1):
        a = indices[n]
        b = indices[n+1]
        longueur = donnees["distance"][b] - donnees["distance"][a]
        pente = ((donnees["altitude"][b] - donnees["altitude"][a])/(donnees["distance"][b] - donnees["distance"][a]))*100
        duree = donnees["temps"][b] - donnees["temps"][a]
        pentes.append(pente)
        temps_mesures.append(duree)
        ## puissance moyenne du km = travail / durée (travail par la méthode des trapèzes)
        travail = 0
        for q in range(a, b):
            dt = donnees["temps"][q+1] - donnees["temps"][q]
            travail = travail + dt*(donnees["puissance"][q] + donnees["puissance"][q+1])/2
        puissances.append(travail/duree)
        sections.append(Parcours(longueur, pente, 0, 0, 1.1, 0.004))
    return sections, puissances, temps_mesures

def lire_poids(nom_fichier):
    """Renvoie le poids du cycliste (kg) enregistré dans son profil Garmin (message user_profile)."""
    for message in FitFile(nom_fichier).get_messages("user_profile"):
        poids = message.get_value("weight")
    return poids
