"""Capteur infrarouge de présence."""
class InfraredSensor:
    def __init__(self, pin):
        self.pin = pin
        # TODO : configurer le GPIO selon la référence du module IR.
    def object_detected(self):
        raise NotImplementedError
