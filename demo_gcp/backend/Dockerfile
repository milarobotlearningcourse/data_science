# L'image de départ : Linux avec Python 3.11, en version légère
FROM python:3.11-slim

# Le dossier de travail dans le conteneur
WORKDIR /app

# Les dépendances d'abord : cette étape reste en cache tant que la ligne ne change pas
RUN pip install --no-cache-dir "flask>=3,<4"

# Le code ensuite
COPY app.py .

# La commande lancée au démarrage du conteneur
CMD ["python", "app.py"]
