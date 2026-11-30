"""Le frontend : une page Streamlit qui interroge le backend."""
import os

import requests
import streamlit as st

# L'adresse du backend vient de l'environnement : elle change selon l'endroit où l'app tourne.
BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:8081")

st.title("Démo : un frontend et un backend")
st.caption(f"Backend : {BACKEND_URL}")

x = st.number_input("x", value=21.0)

if st.button("Envoyer au backend"):
    response = requests.get(f"{BACKEND_URL}/predict", params={"x": x}, timeout=10)
    response.raise_for_status()  # une erreur claire si le backend répond mal
    st.json(response.json())  # affiche la réponse du backend
