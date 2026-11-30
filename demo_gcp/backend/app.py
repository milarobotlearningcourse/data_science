"""Le backend : un petit service web qui joue le rôle du modèle."""
import os

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def health():
    # Une route pour vérifier que le service répond.
    return jsonify({"status": "ok"})


@app.get("/predict")
def predict():
    # Notre « modèle » multiplie x par deux. Un vrai service chargerait un modèle ici.
    x = float(request.args.get("x", 0))
    return jsonify({"x": x, "prediction": 2 * x})


if __name__ == "__main__":
    # 0.0.0.0 : accepter les requêtes venant de l'extérieur du conteneur.
    # PORT : Cloud Run indique dans cette variable le port sur lequel écouter.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
