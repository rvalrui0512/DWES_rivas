# Ejercicio 52 Simulador de Reservas en un Hotel, hay que hacerlo con clases

# Desarrolla un programa que simule la reserva de habitaciones en un hotel. El programa debe permitir:

#     Agregar una reserva (nombre del cliente, número de noches, tipo de habitación).
#     Cancelar una reserva.
#     Calcular el costo total de una reserva.
#     Mostrar el resumen de todas las reservas.
#     Salir.

# Requerimientos:

#     Usa un diccionario para almacenar las reservas, donde las claves son los nombres de los clientes y los valores son otro diccionario con el número de noches y tipo de habitación.
#     Usa comprehensions para calcular costos de reserva.
#     Usa un menú estilo switch para navegar entre las opciones.
#     Implementa manejo de excepciones para validar entradas numéricas y gestionar errores.

#crea la excepcion como una clase, la lanzas y por ultimo 
class ReservaEixstenteError(Exception):
    def __init__(self, nombre_cliente):
        super().__init__(f"el cliente {nombre_cliente} ya tiene una reserva existente.")

class Reserva:
    def __init__(self,noches,tipo_habitacion):
        self.noches = noches
        self.tipo_habitacion = tipo_habitacion

    def __str__(self):
        return f"Número de noches: {self.noches}, Tipo de habitación: {self.tipo_habitacion}"
        
class Hotel:
    def __init__(self,nombre):
        self.nombre = nombre
        self.reservas = {}
    
    def agregar_reserva(self,nombre_cliente,noches,tipo_habitacion):
        if nombre_cliente in self.reservas:
            raise ReservaEixstenteError(nombre_cliente)
        else:
            self.reservas[nombre_cliente] = Reserva(noches,tipo_habitacion)
        print(f"Reserva agregada para {nombre_cliente}.")

    def cancelar_reserva(self,nombre_cliente):
        if nombre_cliente in self.reservas:
            del self.reservas[nombre_cliente]
            print(f"Reserva cancelada para {nombre_cliente}.")
        else:
            print(f"No existe una reserva para {nombre_cliente}.")
    
    def calcular_costo_reserva(self,nombre_cliente):
        costos_habitacion = {
            "individual": 50,
            "doble": 90,
            "suite": 150
        }
        if nombre_cliente in self.reservas:
            reserva = self.reservas[nombre_cliente]
            costo_por_noche = costos_habitacion.get(reserva.tipo_habitacion, 0)
            costo_total = costo_por_noche * reserva.noches
            return costo_total
        else:
            print(f"No existe una reserva para {nombre_cliente}.")
        
    def mostrar_resumen_reservas(self):
        if not self.reservas:
            print("No hay reservas.")
        else:
            for nombre_cliente, reserva in self.reservas.items():
                print(f"Cliente: {nombre_cliente}, {reserva}")
    
def menu():
    hotel = Hotel("Hotel Python")
    while True:
        print("\n--- Menú de Reservas del Hotel ---")
        print("1. Agregar Reserva")
        print("2. Cancelar Reserva")
        print("3. Calcular Costo de Reserva")
        print("4. Mostrar Resumen de Reservas")
        print("5. Salir")
        
        opcion = input("Seleccione una opción (1-5): ")
        
        if opcion == "1":
            nombre_cliente = input("Nombre del cliente: ")
            try:
                noches = int(input("Número de noches: "))
            except ValueError:
                print("Por favor, ingrese un número válido para las noches.")
                continue
            tipo_habitacion = input("Tipo de habitación (individual/doble/suite): ").lower()
            try:
                hotel.agregar_reserva(nombre_cliente, noches, tipo_habitacion)
            except ReservaEixstenteError as e:
                print(e)
        
        elif opcion == "2":
            nombre_cliente = input("Nombre del cliente para cancelar reserva: ")
            hotel.cancelar_reserva(nombre_cliente)
        
        elif opcion == "3":
            nombre_cliente = input("Nombre del cliente para calcular costo: ")
            costo = hotel.calcular_costo_reserva(nombre_cliente)
            if costo is not None:
                print(f"El costo total de la reserva para {nombre_cliente} es: ${costo}")
        
        elif opcion == "4":
            hotel.mostrar_resumen_reservas()

        elif opcion == "5":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")
if __name__ == "__main__":
    menu()
        



