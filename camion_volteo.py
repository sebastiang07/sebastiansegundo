from sistema_transporte import SistemaTransporte


class CamionVolteo(SistemaTransporte):
    def __init__(self, nombre, codigo, capacidad_carga, volumen_tolva, estado="inactivo"):
        super().__init__(nombre, codigo, capacidad_carga, estado)
        self.volumen_tolva = volumen_tolva
        self.volumenTolva = volumen_tolva

    def descargar_material(self):
        return "El camion esta descargando material"

    def descargarMaterial(self):
        return self.descargar_material()

    def mostrar_informacion(self):
        return (
            f"{super().mostrar_informacion()}\n"
            f"Volumen de tolva: {self.volumen_tolva} m3"
        )
