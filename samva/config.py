from pathlib import Path

IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
SAVED_MODEL_PATH = Path(__file__).parent.parent / "model.keras"

#J'ai utilise l'AI pour generer cette data car c'est juste de la repetition, on apprend rien en copiant cette data donc c'est ok
CATEGORY_NAMES: list[str] = [
    "Limite de vitesse 20 km/h",
    "Limite de vitesse 30 km/h",
    "Limite de vitesse 50 km/h",
    "Limite de vitesse 60 km/h",
    "Limite de vitesse 70 km/h",
    "Limite de vitesse 80 km/h",
    "Fin de limite de vitesse 80 km/h",
    "Limite de vitesse 100 km/h",
    "Limite de vitesse 120 km/h",
    "Dépassement interdit",
    "Dépassement interdit aux camions",
    "Priorité à la prochaine intersection",
    "Route prioritaire",
    "Cédez le passage",
    "Stop",
    "Circulation interdite",
    "Interdit aux camions",
    "Sens interdit",
    "Danger général",
    "Virage dangereux à gauche",
    "Virage dangereux à droite",
    "Succession de virages",
    "Route cahoteuse",
    "Chaussée glissante",
    "Rétrécissement à droite",
    "Travaux",
    "Feux tricolores",
    "Passage piétons",
    "Enfants",
    "Cyclistes",
    "Risque de verglas",
    "Passage d'animaux sauvages",
    "Fin des interdictions",
    "Obligation de tourner à droite",
    "Obligation de tourner à gauche",
    "Obligation d'aller tout droit",
    "Tout droit ou à droite",
    "Tout droit ou à gauche",
    "Contourner par la droite",
    "Contourner par la gauche",
    "Rond-point",
    "Fin d'interdiction de dépasser",
    "Fin d'interdiction de dépasser (camions)",
]

#s'assurer qu'il en manque pas (pas obligatoire mais bon pour le debug si jamais)
assert len(CATEGORY_NAMES) == NUM_CATEGORIES