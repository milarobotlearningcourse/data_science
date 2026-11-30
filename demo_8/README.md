# Démo 8 : les séries temporelles, prévoir la demande d’électricité du Québec

[English version](README_en.md)

Cette démo prévoit la **demande d’électricité du Québec**, heure par heure, avec les outils du cours 22 sur les séries temporelles : les valeurs passées servent de caractéristiques, un modèle linéaire autorégressif apprend à prédire la suivante, et nous regardons ce qui arrive quand les données changent avec les saisons. Elle se termine par une comparaison avec **Timestral**, un modèle de fondation pour les séries temporelles publié par Mistral en octobre 2026, utilisé sans entraînement.

## Notebook

| Notebook | Français | Colab | English |
|---|---|---|---|
| **01 — Les séries temporelles** | [Ouvrir](notebooks/fr/01_series_temporelles.ipynb) | [Ouvrir dans Colab](https://colab.research.google.com/github/milarobotlearningcourse/data_science/blob/main/demo_8/notebooks/fr/01_series_temporelles.ipynb) | À venir |

| Section | Contenu | Durée indicative |
|---|---|---|
| Les données | La demande horaire de 2019 à 2023, et ce qui s’y répète | 2 min |
| A. Séparer selon le temps | Découpage mélangé ou chronologique, `TimeSeriesSplit` | 5 min |
| B. L’autorégression, c’est une régression | *Baselines*, tableau des retards, modèle linéaire, choix de q, prévision sur 48 heures | 10 min |
| C. Quand la distribution bouge | Série non stationnaire, modèle figé ou réentraîné, variable cachée | 6 min |
| D. Un modèle de fondation, sans entraînement | Timestral-5M, intervalles de prédiction, comparaison finale | 5 min |
| À retenir | Résumé et lien avec le déploiement | 2 min |

Le notebook compte deux exercices **À vous** : écrire la *baseline* « la même heure la semaine dernière », avec une réponse de référence à ouvrir après avoir essayé, puis choisir le nombre de retards du modèle.

## Configuration et données

Le notebook fonctionne sur macOS, Linux et Windows, sans carte graphique, et s’exécute en moins d’une minute. **Google Colab est le plus simple :** pandas et scikit-learn y sont déjà installés, et la section D installe Timestral elle-même. Sinon, utilisez l’environnement commun décrit dans le [README du dépôt](../README.md), avec le groupe de dépendances de cette démo :

```sh
git pull --ff-only
uv sync --group timeseries
```

Les sections A à C n’ont besoin que de pandas et de scikit-learn : `uv sync` suffit. Le groupe `timeseries` ajoute PyTorch et [Timestral](https://github.com/mistralai/timestral) (version 1.0.0, installée depuis GitHub) pour la section D. Sur Linux, PyTorch télécharge aussi les bibliothèques CUDA (environ 5 Go), même sans carte NVIDIA : préférez alors Colab si votre connexion ou votre disque sont limités. La section D télécharge les poids de [Timestral-5M](https://huggingface.co/mistralai/Timestral-5M) (21 Mo) depuis Hugging Face.

Les données sont dans le fichier [`demande_electricite_quebec_2019_2023.csv`](demande_electricite_quebec_2019_2023.csv) : la demande moyenne de chaque heure, en mégawatts, de 2019 à 2023. Elles viennent de l’[Historique de la demande d’électricité au Québec](https://www.hydroquebec.com/documents-donnees/donnees-ouvertes/historique-demande-electricite-quebec/) d’Hydro-Québec, publié sous licence [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.fr). Le script [`preparer_donnees.py`](preparer_donnees.py) réunit les cinq fichiers annuels et les met sur une grille horaire régulière : il fait la moyenne de l’heure en double au retour à l’heure normale, comble par interpolation les 50 heures sans valeur et corrige une date mal saisie.

<sub>Préparé par Jaydan Aladro</sub>
