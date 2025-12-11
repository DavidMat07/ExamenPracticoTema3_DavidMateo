class Habitacion:
    def __init__(self, nombre, superficie, ventana):
        self.nombre = nombre
        self.superficie = superficie
        self.ventana = ventana

    def __str__(self):
        texto = f"Nombre: {self.nombre}\n"
        texto += f"Tamaño: {self.superficie} m²\n"
        texto += f"Tiene ventanas: {self.ventana}\n"
        return texto


class Inquilino:
    def __init__(self, nombre, dni, telefono):
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono
        self.vivienda = None
        self.habitacion = None  

    def __str__(self):
        texto = f"Nombre inquilino: {self.nombre}\n"
        texto += f"Teléfono: {self.telefono}\n"
        texto += f"DNI: {self.dni}\n"
        return texto


class Vivienda:
    def __init__(self, calle, numero, ciudad, superficie, precio_men, estado):
        self.calle = calle
        self.numero = numero
        self.ciudad = ciudad
        self.superficie = superficie
        self.precio_men = precio_men
        self.estado = estado

        self.habitacion = None
        self.inquilino = None

    def asignar_habitacion(self, habitacion):
        self.habitacion = habitacion

    def asignar_inquilino(self, inquilino):
        self.inquilino = inquilino
        inquilino.vivienda = self

    def __str__(self):
        texto = f"Dirección: {self.calle} {self.numero}, {self.ciudad}\n"
        texto += f"Superficie: {self.superficie} m²\n"
        texto += f"Precio mensual: {self.precio_men} €\n"
        texto += f"Estado: {self.estado}\n"
        return texto


class Pisos(Vivienda):
    def __init__(self, calle, numero, ciudad, superficie, precio_men, estado,
                 num_plantas, num_puerta, garaje, trastero):
        super().__init__(calle, numero, ciudad, superficie, precio_men, estado)
        self.num_plantas = num_plantas
        self.num_puerta = num_puerta
        self.garaje = garaje
        self.trastero = trastero

    def __str__(self):
        texto = super().__str__()
        texto += f"Plantas: {self.num_plantas}\n"
        texto += f"Puerta: {self.num_puerta}\n"
        texto += f"Garaje: {self.garaje}\n"
        texto += f"Trastero: {self.trastero}\n"
        return texto


class Unifamiliar(Vivienda):
    def __init__(self, calle, numero, ciudad, superficie, precio_men, estado,
                 patio, adosado, aislado, plaza):
        super().__init__(calle, numero, ciudad, superficie, precio_men, estado)
        self.patio = patio
        self.adosado = adosado
        self.aislado = aislado
        self.plaza = plaza

    def __str__(self):
        texto = super().__str__()
        texto += f"Patio: {self.patio}\n"
        texto += f"Adosado: {self.adosado}\n"
        texto += f"Aislado: {self.aislado}\n"
        texto += f"Plaza: {self.plaza}\n"
        return texto


class ComunidadVecinos:
    def __init__(self, nombre, direccion_ref, presupuesto):
        self.nombre = nombre
        self.direccion_ref = direccion_ref
        self.presupuesto = presupuesto
        self.viviendas = []

    def agregar_vivienda(self, vivienda):
        self.viviendas.append(vivienda)

    def __str__(self):
        texto = f"Comunidad: {self.nombre}\n"
        texto += f"Dirección: {self.direccion_ref}\n"
        texto += f"Presupuesto: {self.presupuesto} €\n"
        texto += f"Nº de viviendas: {len(self.viviendas)}\n"
        return texto


if __name__ == "__main__":

    # CREACIÓN DE PISOS
    piso1 = Pisos("Calle Osuna", "Nº 20", "Marbella", 100, 700, "Ocupado",
                  2, "A", "NO", "SI")
    habitacion1 = Habitacion("Dormitorio", 25, "SI")

    # CREACIÓN DE INQUILINOS
    inquilino1 = Inquilino("Ana", "12345678A", "600123123")

    # ASIGNACIÓN DE INQUILINO A PISO
    piso1.asignar_inquilino(inquilino1)

    # ASIGNACIÓN DE HABITACIÓN A PISO (corregido)
    piso1.asignar_habitacion(habitacion1)

    # CREACIÓN DE COMUNIDAD DE VECINOS
    comunidad1 = ComunidadVecinos("Comunidad El Mirador", "Calle Central 5", 5000)

    # AGREGACIÓN DE VIVIENDA A LA COMUNIDAD
    comunidad1.agregar_vivienda(piso1)

    # MOSTRAR INFORMACIÓN
    print(comunidad1)
    print(piso1)
    print(inquilino1)
    print(habitacion1)

