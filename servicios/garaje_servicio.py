from modelos.vehiculo import Vehiculo

class GarajeServicio:

    def __init__(self):
        self.vehiculos = []

    def agregar_vehiculo(self, placa, marca, propietario):

        if not placa or not marca or not propietario:
            return False, "Todos los campos son obligatorios"

        vehiculo = Vehiculo(placa, marca, propietario)
        self.vehiculos.append(vehiculo)

        return True, "Vehículo registrado correctamente"

    def listar_vehiculos(self):
        return self.vehiculos