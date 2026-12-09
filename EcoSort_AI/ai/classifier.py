"""Chargement et exécution du modèle TensorFlow Lite."""
class WasteClassifier:
    def __init__(self, model_path, labels_path):
        self.model_path = model_path
        self.labels_path = labels_path
        # TODO : initialiser l'interpréteur TFLite et charger les étiquettes.
    def predict(self, image):
        # TODO : prétraiter l'image, exécuter l'inférence et retourner classe + score.
        raise NotImplementedError
