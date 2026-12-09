"""Capteur de distance VL53L0X via I2C."""
class DistanceSensor:
    def __init__(self, address=0x29):
        self.address = address
        # TODO : initialiser le capteur et vérifier le bus I2C.
    def get_distance_mm(self):
        raise NotImplementedError
