# Démo : déployer un frontend et un backend sur Google Cloud

Deux petits services qui se parlent, d’abord sur votre machine, puis sur [Cloud Run](https://cloud.google.com/run) :

- le **backend** ([`backend/app.py`](backend/app.py)) est une API Flask. Elle joue le rôle du modèle : `/predict?x=21` renvoie `{"x": 21.0, "prediction": 42.0}`;
- le **frontend** ([`frontend/app.py`](frontend/app.py)) est une page Streamlit. Elle envoie un nombre au backend et affiche sa réponse.

Chaque service a son `Dockerfile`, donc son image et son conteneur.

## L’idée à retenir : `BACKEND_URL`

Le frontend ne contient pas l’adresse du backend. Il la lit dans la variable d’environnement `BACKEND_URL`, et seule cette valeur change d’un endroit à l’autre :

| Où tourne l’app | `BACKEND_URL` |
|---|---|
| Sur votre machine, avec docker compose | `http://backend:8080` |
| Sur Cloud Run, deux services | l’URL du service backend, `https://demo-backend-….run.app` |

Deux autres règles permettent à un conteneur de tourner sur Cloud Run : écouter sur `0.0.0.0`, et écouter sur le port que Cloud Run donne dans la variable `PORT`.

## 1. Sur votre machine

Il faut [Docker](https://docs.docker.com/get-docker/). À partir de ce dossier :

```sh
docker compose up --build
```

- Le frontend : <http://localhost:8080>
- Le backend seul : <http://localhost:8081/predict?x=21>

Le fichier [`docker-compose.yaml`](docker-compose.yaml) construit les deux images, lance les deux conteneurs et donne `BACKEND_URL` au frontend. `Ctrl+C` arrête le tout.

## 2. Préparer Google Cloud (une seule fois)

### Installer la CLI `gcloud`

Sur macOS avec Homebrew :

```sh
brew install --cask gcloud-cli
```

Pour Windows et Linux, suivez le [guide d’installation](https://cloud.google.com/sdk/docs/install). Ouvrez ensuite un nouveau terminal et connectez-vous. La commande ouvre votre navigateur :

```sh
gcloud auth login
```

Utilisez le **même compte Google** dans le terminal et dans la [console](https://console.cloud.google.com). Dans la console, le compte est l’avatar en haut à droite; dans le terminal, c’est `gcloud auth list`.

### Créer un projet

Tout ce qu’on crée sur Google Cloud appartient à un **projet**. Créez-le dans la console : cliquez sur le sélecteur de projet, en haut à gauche, puis sur **New project**.

Un projet a un **nom**, que vous pouvez changer, et un **ID**, qui est définitif. C’est l’ID qu’on donne à `gcloud`. Quelques règles pour l’ID :

- de 6 à 30 caractères : lettres minuscules, chiffres et tirets;
- unique dans tout Google Cloud : ajoutez quelques chiffres s’il est déjà pris;
- certains mots sont refusés, avec l’erreur `project_id contains prohibited words`. Choisissez alors un autre ID.

Le sélecteur de projet affiche le **nom** des projets, et seulement les plus récents : un nouveau projet se trouve sous l’onglet **All**.

Dites ensuite à `gcloud` de travailler dans ce projet, puis vérifiez :

```sh
gcloud config set project MON_ID_DE_PROJET
gcloud config list
```

### Activer les services

Chaque service de Google Cloud doit être activé une fois par projet. Nous en utilisons trois : Cloud Run fait tourner les conteneurs, Cloud Build construit les images et Artifact Registry les conserve.

```sh
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
```

## 3. Déployer sur Cloud Run

Lancez les commandes à partir de ce dossier. Docker n’est pas nécessaire ici : les images sont construites dans le cloud.

### Le backend

```sh
gcloud run deploy demo-backend --source ./backend --region us-central1 --allow-unauthenticated --max-instances 1
```

Avec `--source`, cette seule commande fait trois choses :

1. elle envoie le dossier `backend/` à **Cloud Build**, qui construit l’image à partir du `Dockerfile`;
2. elle enregistre l’image dans **Artifact Registry**. La première fois, `gcloud` demande s’il peut y créer un dépôt d’images : répondez `Y`;
3. elle déploie l’image sur **Cloud Run**.

Les autres options :

- `--region us-central1` : le centre de données où tourne le service;
- `--allow-unauthenticated` : le service est public, sans connexion;
- `--max-instances 1` : une seule instance au plus, ce qui borne aussi ce que le service peut coûter.

Deux erreurs fréquentes à cette étape :

- `PERMISSION_DENIED: Build failed because the default service account is missing required IAM permissions` : vous venez d’activer les services, et les permissions ne sont pas encore en place. Attendez quelques minutes, puis relancez la même commande;
- `could not find source [./backend]` : vous n’êtes pas dans le dossier `demo_gcp`.

Après une à deux minutes, la commande affiche un `Service URL`. Ouvrez `SERVICE_URL/predict?x=21` dans votre navigateur : vous devez voir `{"prediction":42.0,"x":21.0}`.

Pour retrouver l’URL plus tard :

```sh
gcloud run services describe demo-backend --region us-central1 --format "value(status.url)"
```

Cette commande affiche une adresse d’une autre forme, `https://demo-backend-….a.run.app`. Un service Cloud Run a deux adresses, et les deux fonctionnent.

### Le frontend

Donnez l’URL du backend au frontend avec `--set-env-vars`, sans barre oblique à la fin :

```sh
gcloud run deploy demo-frontend --source ./frontend --region us-central1 --allow-unauthenticated --max-instances 1 --set-env-vars BACKEND_URL=URL_DU_BACKEND
```

Ouvrez le `Service URL` du frontend. Sous le titre, la page affiche l’adresse du backend qu’elle utilise. Cliquez sur le bouton : la réponse vient du backend, qui tourne dans un autre service.

Pour voir vos deux services :

```sh
gcloud run services list
```

**Attention :** `--allow-unauthenticated` rend les deux services publics. C’est acceptable pour cette démo, qui ne contient rien de sensible. Le jalon 3 protège son app avec Identity-Aware Proxy.

## 4. Où regarder dans la console

Vérifiez d’abord que le bon projet est sélectionné, en haut à gauche. Les noms des pages et des onglets sont donnés en anglais, la langue par défaut de la console.

| Page | Ce qu’on y trouve |
|---|---|
| [Cloud Run](https://console.cloud.google.com/run) | Vos deux services, leur région et leur URL. Cliquez sur un service pour voir le détail. |
| [Cloud Build → History](https://console.cloud.google.com/cloud-build/builds) | Une ligne par construction d’image, avec sa durée et son journal. C’est ici qu’on cherche quand un déploiement échoue pendant la construction. |
| [Artifact Registry](https://console.cloud.google.com/artifacts) | Le dépôt `cloud-run-source-deploy` et les images qu’il contient, une par service. |

Dans la page d’un service Cloud Run :

- **l’URL** du service est en haut de la page;
- **Logs** : ce que le conteneur écrit. Pour le backend, on y voit une ligne par requête reçue. C’est ici qu’on cherche quand le service démarre mal;
- **Revisions** : chaque déploiement crée une révision. On y voit l’image utilisée, le port, et les variables d’environnement comme `BACKEND_URL`;
- **Metrics** : le nombre de requêtes et le nombre d’instances. Sans visite, le nombre d’instances retombe à zéro;
- **YAML** : la description complète du service, celle que `gcloud` a écrite pour vous à partir de vos options.

## 5. Nettoyer

Supprimez les deux services, puis le dépôt d’images :

```sh
gcloud run services delete demo-frontend --region us-central1
gcloud run services delete demo-backend --region us-central1
gcloud artifacts repositories delete cloud-run-source-deploy --location us-central1
```

Il reste un petit bucket Cloud Storage, `run-sources-MON_ID_DE_PROJET-us-central1`, où `--source` a envoyé le code des deux dossiers (quelques kilo-octets). Pour le supprimer aussi :

```sh
gcloud storage rm -r gs://run-sources-MON_ID_DE_PROJET-us-central1
```

Si le projet ne sert qu’à cette démo, le supprimer efface tout d’un coup :

```sh
gcloud projects delete MON_ID_DE_PROJET
```

## Et le jalon 3 ?

Ici, `--source` fait trois étapes d’un coup. Dans le jalon 3, vous les écrivez vous-mêmes : un fichier `cloudbuild.yaml` construit l’image et l’envoie dans Artifact Registry, puis vous déployez l’image sur Cloud Run.
