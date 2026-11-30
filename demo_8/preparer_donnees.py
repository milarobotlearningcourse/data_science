"""Construit demande_electricite_quebec_2019_2023.csv à partir des fichiers d'Hydro-Québec.

Source : Hydro-Québec, « Historique de la demande d'électricité au Québec », licence CC BY-NC 4.0.
https://www.hydroquebec.com/documents-donnees/donnees-ouvertes/historique-demande-electricite-quebec/

Utilisation, à la racine du dépôt (openpyxl ne fait pas partie de l'environnement commun) :

    uv run --with openpyxl python demo_8/preparer_donnees.py
"""
from pathlib import Path

import pandas as pd

URL = "https://www.hydroquebec.com/data/documents-donnees/donnees-ouvertes/xlsx/historique-demande/{year}-demande-electricite-quebec.xlsx"
OUTPUT = Path(__file__).parent / "demande_electricite_quebec_2019_2023.csv"

frames = []
for year in range(2019, 2024):
    frame = pd.read_excel(URL.format(year=year), storage_options={"User-Agent": "Mozilla/5.0"})
    frame.columns = ["date", "demande_mw"]
    frame["date"] = pd.to_datetime(frame["date"])
    frames.append(frame)

# La dernière ligne du fichier de 2021 porte la date 2023-01-01 00:00 au lieu de 2022-01-01 00:00.
frames[2].loc[frames[2].index[-1], "date"] = pd.Timestamp("2022-01-01 00:00")

demand = pd.concat(frames).groupby("date")["demande_mw"].mean()  # heure doublée au retour à l'heure normale : moyenne
hours = pd.date_range(demand.index.min(), "2023-12-31 23:00", freq=pd.Timedelta(hours=1))
demand = demand.reindex(hours)                                    # grille horaire régulière : les heures absentes deviennent NaN
print("Heures sans valeur, comblées par interpolation :", int(demand.isna().sum()))
demand = demand.interpolate("time").round(2)
demand.rename_axis("date").to_csv(OUTPUT)
print(len(demand), "heures, du", demand.index[0], "au", demand.index[-1], "->", OUTPUT.name)
