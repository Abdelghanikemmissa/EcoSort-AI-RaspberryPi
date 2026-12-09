"""Capteur inductif LJ12A3 via interface électrique adaptée."""
class InductiveSensor:
    def __init__(self, input_pin):
        self.input_pin = input_pin
        # TODO : confirmer la variante NPN/PNP et l'interface d'isolation.
    def metal_detected(self):
        raise NotImplementedError
