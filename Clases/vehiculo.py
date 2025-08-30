class vehiculo:
    def __init__(self, VINchasis, VINmotor,fechafabricacion):
        self._VINchasis = VINchasis
        self._VINmotor = VINmotor
        self._fechafabricacion = fechafabricacion 


    @property
    def VINchasis(self):
        return self._VINchasis 

    @property
    def VINmotor(self):
        return self._VINmotor

    @property
    def fechafabri(self):
        return self._fechafabri

    @VINchasis.setter
    def VINchasis(self, chasis: str):
        self._VINchasis = chasis 

    @VINmotor.setter
    def VINmotor(self, motor: str):
        self._VINmotor = motor

    @fechafabri.setter
    def fechafabri(self, fecha: str):
        self._fechafabri = fecha
