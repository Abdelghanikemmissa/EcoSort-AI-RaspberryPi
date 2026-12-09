"""Écran LCD 16x2 via I2C."""
class LCD:
    def __init__(self, address=0x27):
        self.address = address
        # TODO : confirmer adresse I2C et compatibilité des niveaux logiques.
    def show_status(self, line1, line2=""):
        raise NotImplementedError
