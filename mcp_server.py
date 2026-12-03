import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3" #pour pas que les messages de tensorflow affectent fastmcp
import sys
from pathlib import Path

from fastmcp import FastMCP
from keras.utils import to_categorical

import samva.model
import logging
import numpy
import samva.config as cfg
from samva.data import load_image

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp_server")
mcp = FastMCP("Server")

#Ici et pas dans main car ça fait juste importer, ça call pas le main. Donc ca va run au import (souvent avec fastmcp call).
model = samva.model.get_saved_model()
if model is None:
    logger.error("Modele introuvable, veuillez le charger avec: uv run python -m samva <path du gtsrb>")
else:
    logger.info("Le modele est charge. Lancement du serveur...")

is_ready = model is not None


@mcp.tool()
def analyze_sign(image_path: str) -> str:
    if model is None or not is_ready:
        return "ERREUR: Modele pas pret ou introuvable."
    image = load_image(Path(image_path))
    if image is None:
        return "ERREUR: Image introuvable."
    batch = numpy.expand_dims(image, axis=0) #ajouter une nouvelle dimention pour avoir le bon format pour predict (il veut une batch)
    probabilities = model.predict(batch, verbose=0)[0]
    best = int(numpy.argmax(probabilities))
    return f"Panneau trouve: {cfg.CATEGORY_NAMES[best]} avec confiance de {probabilities[best]:.1%}"

@mcp.resource("samva://categories")
def categories() -> list[str]:
    return cfg.CATEGORY_NAMES

#risque que j'ai remarqué: ca peut faire du surapprentissage si appelé trop de fois sur la meme image
@mcp.tool()
def train_sign(image_path: str, expected_category: int) -> str:
    global is_ready
    if model is None or not is_ready:
        return "ERREUR: Modele pas pret ou introuvable."
    if not 0 <= expected_category < cfg.NUM_CATEGORIES:
        return "ERREUR: La categorie existe pas."
    image = load_image(Path(image_path))
    if image is None:
        return "ERREUR: Image introuvable."

    is_ready = False #on veut pas utiliser les autres tools quand ca s'entraine

    try:
        batch = numpy.expand_dims(image, axis=0)
        label = to_categorical([expected_category], cfg.NUM_CATEGORIES)
        model.fit(batch, label, epochs=1, verbose=0)
        model.save(cfg.SAVED_MODEL_PATH)  # sinon il oublie au prochain lancement du serveur
    finally:
        #remettre le flag pour re activer l'utilisation des tools
        is_ready = True

    return "Entrainement termine"


if __name__ == "__main__":
    if model is None:
        sys.exit(1)
    mcp.run()