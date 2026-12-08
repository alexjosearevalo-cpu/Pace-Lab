from fitparse import FitFile
from classe import Parcours
def lire_fit(23675768269_ACTIVITY.fit):
    """Lit un fichier .fit et renvoie un dictionnaire de listes (sans points incomplets).
    Le temps est converti en secondes depuis le départ."""
    donnees = {"temps": [], "distance": [], "altitude": [], "vitesse": [], "puissance": []}
    for record in FitFile(23675768269_ACTIVITY.fit).get_messages("record"):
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
