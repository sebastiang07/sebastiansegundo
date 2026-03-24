from banda_transportadora import BandaTransportadora
from camion_volteo import CamionVolteo


def main():
    banda = BandaTransportadora(
        nombre="Banda Transportadora",
        codigo="ST001",
        capacidad_carga=2000,
        longitud=15,
    )
    camion = CamionVolteo(
        nombre="Camion de Volteo",
        codigo="ST002",
        capacidad_carga=8000,
        volumen_tolva=10,
    )

    banda.activar()
    camion.activar()

    print(banda.mostrar_informacion())
    print(banda.transportar_material())
    print()
    print(camion.mostrar_informacion())
    print(camion.descargar_material())


if __name__ == "__main__":
    main()
