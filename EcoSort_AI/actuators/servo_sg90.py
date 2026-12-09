"""Servomoteur SG90 : commande du volet."""
class GateServo:
    def __init__(self, pin):
        self.pin = pin
        # TODO : initialiser PWM et calibrer ouvert/fermé.
    def open_gate(self):
        raise NotImplementedError
    def close_gate(self):
        raise NotImplementedError
