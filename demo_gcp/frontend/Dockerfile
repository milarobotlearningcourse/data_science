# L'image de départ : Linux avec Python 3.11, en version légère
FROM python:3.11-slim

# Le dossier de travail dans le conteneur
WORKDIR /app

# Les dépendances d'abord : cette étape reste en cache tant que la ligne ne change pas
RUN pip install --no-cache-dir "streamlit>=1.40,<2" "requests>=2,<3"

# Le code ensuite
COPY app.py .

# La commande lancée au démarrage du conteneur.
# Écrite sans crochets pour que le shell remplace ${PORT:-8080} : le port donné par Cloud Run, sinon 8080.
CMD streamlit run app.py --server.address 0.0.0.0 --server.port ${PORT:-8080}
