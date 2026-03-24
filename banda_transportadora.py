from sistema_transporte import SistemaTransporte


class BandaTransportadora(SistemaTransporte):
    def __init__(self, nombre, codigo, capacidad_carga, longitud, estado="inactivo"):
        super().__init__(nombre, codigo, capacidad_carga, estado)
        self.longitud = longitud

    def transportar_material(self):
        return "La banda esta transportando material"

    def transportarMaterial(self):
        return self.transportar_material()

    def mostrar_informacion(self):
        return (
            f"{super().mostrar_informacion()}\n"
            f"Longitud: {self.longitud} m"
        )
