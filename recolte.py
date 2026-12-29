import csv
import time
import requests

URL = "https://portail-api-data.montpellier.fr/ngsi-ld/v1/entities"
PAUSE = 600
NB_RELEVES = 33


def relever(nom, type_lieu, libre, total):
    reponse = requests.get(URL, params={"type": type_lieu, "limit": 1000}, timeout=60)
    jour = time.strftime("%Y-%m-%d")
    heure = time.strftime("%H:%M")

    with open(nom + ".csv", "a", newline="") as f:
        sortie = csv.writer(f)
        for lieu in reponse.json():
            if libre in lieu:
                sortie.writerow([jour, heure, lieu["id"], lieu[libre]["value"], lieu[total]["value"], lieu[libre]["observedAt"]])

    print(jour, heure, nom, "ok", flush=True)


for i in range(NB_RELEVES):
    try:
        relever("parkings", "OffStreetParking", "availableSpotNumber", "totalSpotNumber")
        relever("velos", "BikeHireDockingStation", "availableBikeNumber", "totalSlotNumber")
    except Exception as erreur:
        print("releve rate :", erreur, flush=True)
    time.sleep(PAUSE)