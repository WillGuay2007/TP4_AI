import numpy
import samva.config as cfg
from pathlib import Path
import cv2

#J'ai refactor load_data pour qu'il utilise le nouveau load_image (puisque je dois maintenant utiliser load_image dans le serveur aussi)
def load_data(dataset_path: Path) -> tuple[list[numpy.ndarray], list[int]]:

    labels: list[int] = []
    images: list[numpy.ndarray] = []

    for category in range(cfg.NUM_CATEGORIES):
        category_path = dataset_path / str(category)
        if not category_path.is_dir():
            continue
        for file in category_path.iterdir():
            image = load_image(file)
            if image is None:
                continue
            labels.append(category)
            images.append(image)

    if not images:
        raise ValueError(f"Pas d'images trouvees dans le fichier {dataset_path}")

    return images, labels

def load_image(path: Path) -> numpy.ndarray | None:
    img = cv2.imread(str(path))
    if img is None:
        return None
    resized = cv2.resize(img, (cfg.IMG_WIDTH, cfg.IMG_HEIGHT))
    return resized / 255