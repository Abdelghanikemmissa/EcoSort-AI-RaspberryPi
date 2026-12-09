# EcoSort AI

Architecture de départ pour un système de tri automatisé avec Raspberry Pi 4.

## Dossiers
- `ai/` : modèle TensorFlow Lite et prétraitement des images.
- `sensors/` : caméra USB, IR, VL53L0X et LJ12A3.
- `actuators/` : servomoteurs MG996R et SG90, LED et buzzer.
- `control/` : décision et séquence de tri.
- `interface/` : LCD 16x2 et boutons.
- `database/` : historique CSV.
- `tests/` : tests individuels.
- `images_test/` : images classées par catégorie.
- `docs/` : schémas et documentation.

## Démarrage
1. Créer un environnement virtuel Python.
2. Installer les dépendances compatibles avec Raspberry Pi OS :
   `pip install -r requirements.txt`
3. Placer le modèle réellement choisi dans `ai/model/`.
4. Compléter `config.py` après validation du schéma de câblage.
5. Tester chaque composant avant l'intégration dans `main.py`.

## Important
Cette archive contient une structure et des fichiers de démarrage, pas un système déjà opérationnel.
Le modèle `.tflite` n'est pas inclus : ajoutez le fichier vérifié depuis sa source.
Vérifier le type NPN/PNP du LJ12A3 et utiliser une interface électrique adaptée.
Ne jamais appliquer de signal 5 V ou 6–36 V directement aux GPIO 3,3 V.
Alimenter les servomoteurs par une alimentation externe dimensionnée, avec GND commun.
