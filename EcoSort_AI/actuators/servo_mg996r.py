"""Servomoteur MG996R : commande du déviateur."""
class DiverterServo:
    def __init__(self, pin):
        self.pin = pin
        # TODO : initialiser PWM et calibrer les angles des bacs.
    def move_to_bin(self, waste_class):
        raise NotImplementedError
