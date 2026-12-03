from .data import load_data
from .model import get_model
import samva.config as cfg
from sklearn.model_selection import train_test_split
import numpy
import sys
import tensorflow as tf
from pathlib import Path

TEST_SIZE = 0.2
EPOCHS = 10

def check_dataset_validity(dataset_path: str) -> bool:
    if len(dataset_path) == 0 or not Path(dataset_path).is_dir():
        print("Please enter valid dataset path. Exiting...")
        return False
    return True

def main() -> None:
    dataset_path = sys.argv[1] if len(sys.argv) > 1 else ""
    if not check_dataset_validity(dataset_path):
        return
    try:
        images, labels = load_data(Path(dataset_path))
    except ValueError as error:
        print(error)
        return
    print("Loading images and labels...")
    labels = tf.keras.utils.to_categorical(labels, cfg.NUM_CATEGORIES)
    x_train, x_test, y_train, y_test = train_test_split(
    numpy.array(images), numpy.array(labels), test_size =
    TEST_SIZE)
    model = get_model()
    print("Training model...")
    model.fit(x_train, y_train, epochs=EPOCHS, validation_data=(x_test, y_test))
    test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=2)
    print("Test loss:", test_loss)
    print("Test accuracy:", test_accuracy)

    model.save(cfg.SAVED_MODEL_PATH)
