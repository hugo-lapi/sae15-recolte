import csv
import time
import requests

URL = "https://portail-api-data.montpellier.fr/ngsi-ld/v1/entities"
PAUSE = 10
NB_RELEVES = 3


def relever(nom, type_lieu, libre):
    reponse = requests.get(URL, params={"type": type_lieu, "limit": 1000})
    jour = time.strftime("%Y-%m-%d")
    heure = time.strftime("%H:%M")

    with open(nom + ".csv", "a", newline="") as f:
        sortie = csv.writer(f)
        for lieu in reponse.json():
            if libre in lieu:
                sortie.writerow([jour, heure, lieu["id"], lieu[libre]["value"]])

    print(jour, heure, nom, "ok")


for i in range(NB_RELEVES):
    relever("parkings", "OffStreetParking", "availableSpotNumber")
    relever("velos", "BikeHireDockingStation", "availableBikeNumber")
    time.sleep(PAUSE)