"""Commande de la LED et du buzzer."""
class Indicators:
    def __init__(self):
        # TODO : configurer les sorties GPIO.
        pass
    def success(self):
        raise NotImplementedError
    def alert(self):
        raise NotImplementedError
