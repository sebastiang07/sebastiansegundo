class SistemaTransporte:
    def __init__(self, nombre, codigo, capacidad_carga, estado="inactivo"):
        self.nombre = nombre
        self.codigo = codigo
        self.capacidad_carga = capacidad_carga
        self.capacidadCarga = capacidad_carga
        self.estado = estado

    def activar(self):
        self.estado = "activo"

    def detener(self):
        self.estado = "inactivo"

    def mostrar_informacion(self):
        return (
            f"Sistema: {self.nombre}\n"
            f"Codigo: {self.codigo}\n"
            f"Capacidad: {self.capacidad_carga} kg\n"
            f"Estado: {self.estado.capitalize()}"
        )

    def mostrarInformacion(self):
        return self.mostrar_informacion()
