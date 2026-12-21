"""Guía de Prácticas #01 - Estructura de Datos
Agenda telefónica con clases, vectores, matriz de resumen y validaciones.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Contacto:
    """Registro de un contacto con atributos tipados."""

    _nombre: str
    _telefono: str
    _correo: str
    _categoria: str
    _edad: int
    _favorito: bool

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def telefono(self) -> str:
        return self._telefono

    @property
    def correo(self) -> str:
        return self._correo

    @property
    def categoria(self) -> str:
        return self._categoria

    @property
    def edad(self) -> int:
        return self._edad

    @property
    def favorito(self) -> bool:
        return self._favorito

    def cambiar_favorito(self, valor: bool) -> None:
        self._favorito = valor

    def fila(self) -> list:
        """Devuelve una fila para visualizar el registro."""
        return [
            self.nombre,
            self.telefono,
            self.correo,
            self.categoria,
            self.edad,
            "Sí" if self.favorito else "No",
        ]


class AgendaTelefonica:
    """Administra el vector de contactos y la matriz de resumen."""

    CATEGORIAS = ("familia", "trabajo", "otro")

    def __init__(self) -> None:
        self.__contactos: List[Contacto] = []  # vector de registros

    @property
    def contactos(self) -> List[Contacto]:
        return self.__contactos.copy()

    def registrar(self, contacto: Contacto) -> None:
        if any(c.telefono == contacto.telefono for c in self.__contactos):
            raise ValueError("Ya existe un contacto con ese número telefónico.")
        self.__contactos.append(contacto)

    def buscar(self, criterio: str) -> List[Contacto]:
        criterio = criterio.strip().lower()
        return [
            c for c in self.__contactos
            if criterio in c.nombre.lower()
            or criterio in c.telefono.lower()
            or criterio in c.correo.lower()
            or criterio in c.categoria.lower()
        ]

    def matriz_resumen(self) -> list[list[int]]:
        """Matriz: filas=categorías; columnas=[no favoritos, favoritos, total]."""
        matriz = []
        for categoria in self.CATEGORIAS:
            grupo = [c for c in self.__contactos if c.categoria == categoria]
            favoritos = sum(1 for c in grupo if c.favorito)
            matriz.append([len(grupo) - favoritos, favoritos, len(grupo)])
        return matriz

    def resumen_texto(self) -> str:
        matriz = self.matriz_resumen()
        lineas = ["Categoría        No fav.  Favoritos  Total", "-" * 46]
        for categoria, fila in zip(self.CATEGORIAS, matriz):
            lineas.append(f"{categoria:<16}{fila[0]:>7}{fila[1]:>11}{fila[2]:>7}")
        total = [sum(columna) for columna in zip(*matriz)]
        lineas.append("-" * 46)
        lineas.append(f"{'TOTAL':<16}{total[0]:>7}{total[1]:>11}{total[2]:>7}")
        return "\n".join(lineas)


def texto_no_vacio(mensaje: str) -> str:
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: el campo no puede quedar vacío.")


def leer_edad() -> int:
    while True:
        try:
            edad = int(input("Edad (1-120): "))
            if 1 <= edad <= 120:
                return edad
            print("Error: la edad debe estar entre 1 y 120.")
        except ValueError:
            print("Error: ingrese un número entero.")


def leer_telefono() -> str:
    while True:
        telefono = input("Número telefónico (7 a 15 dígitos): ").strip()
        if telefono.isdigit() and 7 <= len(telefono) <= 15:
            return telefono
        print("Error: el teléfono debe contener solo de 7 a 15 dígitos.")


def leer_correo() -> str:
    while True:
        correo = input("Correo electrónico: ").strip()
        if "@" in correo and "." in correo.split("@")[-1] and " " not in correo:
            return correo
        print("Error: ingrese un correo con formato válido.")


def leer_categoria() -> str:
    while True:
        categoria = input("Categoría (familia/trabajo/otro): ").strip().lower()
        if categoria in AgendaTelefonica.CATEGORIAS:
            return categoria
        print("Error: seleccione familia, trabajo u otro.")


def leer_favorito() -> bool:
    while True:
        respuesta = input("¿Es favorito? (s/n): ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Error: responda s o n.")


def registrar_interactivo(agenda: AgendaTelefonica) -> None:
    print("\n--- Registrar contacto ---")
    contacto = Contacto(
        _nombre=texto_no_vacio("Nombre completo: "),
        _telefono=leer_telefono(),
        _correo=leer_correo(),
        _categoria=leer_categoria(),
        _edad=leer_edad(),
        _favorito=leer_favorito(),
    )
    try:
        agenda.registrar(contacto)
        print("Contacto registrado correctamente.")
    except ValueError as error:
        print(f"Error: {error}")


def mostrar_contactos(contactos: List[Contacto]) -> None:
    if not contactos:
        print("No existen contactos para mostrar.")
        return
    print("\n--- Contactos ---")
    for indice, contacto in enumerate(contactos, start=1):
        print(
            f"{indice}. {contacto.nombre} | {contacto.telefono} | "
            f"{contacto.correo} | {contacto.categoria} | "
            f"edad: {contacto.edad} | favorito: {'Sí' if contacto.favorito else 'No'}"
        )


def cargar_datos_demo(agenda: AgendaTelefonica) -> None:
    datos = [
        ("Ana Torres", "0991112233", "ana@example.com", "familia", 28, True),
        ("Carlos Mena", "0982223344", "carlos@example.com", "trabajo", 35, False),
        ("Lucía Paredes", "0973334455", "lucia@example.com", "familia", 22, False),
        ("Diego Vela", "0964445566", "diego@example.com", "otro", 41, True),
    ]
    for datos_contacto in datos:
        agenda.registrar(Contacto(*datos_contacto))


def menu() -> None:
    agenda = AgendaTelefonica()
    cargar_datos_demo(agenda)
    while True:
        print("\n========== AGENDA TELEFÓNICA ==========")
        print("1. Registrar contacto")
        print("2. Visualizar contactos")
        print("3. Consultar por criterio")
        print("4. Mostrar reporte de resumen")
        print("5. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_interactivo(agenda)
        elif opcion == "2":
            mostrar_contactos(agenda.contactos)
        elif opcion == "3":
            criterio = texto_no_vacio("Ingrese nombre, teléfono, correo o categoría: ")
            mostrar_contactos(agenda.buscar(criterio))
        elif opcion == "4":
            print("\n--- Matriz y reporte de resumen ---")
            print(agenda.resumen_texto())
        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Error: opción no válida. Seleccione del 1 al 5.")


if __name__ == "__main__":
    menu()
