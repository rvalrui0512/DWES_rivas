# Ejercicio 54: Sistema de Gestión de Empleados

# En esta actividad se desarrollará un sistema simple de gestión de empleados de una empresa.

# Requisitos:

#     Crea una clase Empleado que contenga:
#     Atributo de clase salario_medio que sea una lista en la que al inicializar un nuevo objeto se añada ese salario en ella.
#     Atributos privados nombre, salario, dni.
#     El atributo dni debe ser único, no puede haber dos empleados con el mismo dni.
#     Métodos getters y setters para ambos atributos.
#     Un método de instancia detalles() que muestre la información del empleado.
#     Un método de clase calcular_salario_medio que muestre el salario medio de los empleados.
#     Un método destructor que muestre un mensaje al eliminar el objeto.
#     Crea una subclase Gerente que herede de la clase Empleado.
#     Esta clase debe tener un atributo adicional privado llamado departamento.
#     Sobrescribe el método detalles() para que también muestre el departamento del gerente.
#     Utiliza el método super() para acceder al constructor de la clase Empleado.
#     Agrega un método de instancia llamado descuento_sueldo() que calcule un descuento del 10% al salario y devuelva el salario modificado.
#     Agrega un método estático impuesto() que acepte un salario y devuelva el impuesto (21% del salario).
class Empleado:
    salarios = []
    dnis = set()

    def __init__(self, nombre, salario, dni):
        if dni in Empleado.dnis:
            raise ValueError("El DNI ya existe.")
        self.__nombre = nombre
        self.__salario = salario
        self.__dni = dni
        Empleado.dnis.add(dni)
        Empleado.salarios.append(salario)

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self, salario):
        self.__salario = salario

    @property
    def dni(self):
        return self.__dni

    def detalles(self):
        return f"Nombre: {self.__nombre}, Salario: {self.__salario}, DNI: {self.__dni}"

    @classmethod
    def calcular_salario_medio(cls):
        if cls.salarios:
            return sum(cls.salarios) / len(cls.salarios)
        return 0

    def __del__(self):
        print(f"Empleado {self.__nombre} eliminado.")
    
class Gerente(Empleado):
    def __init__(self, nombre, salario, dni, departamento):
        super().__init__(nombre, salario, dni)
        self.__departamento = departamento

    def detalles(self):
        info_base = super().detalles()
        return f"{info_base}, Departamento: {self.__departamento}"

    def descuento_sueldo(self):
        descuento = self.salario * 0.10
        self.salario -= descuento
        return self.salario

    @staticmethod
    def impuesto(salario):
        return salario * 0.21

emp1 = Empleado("Juan Perez", 3000, "12345678A")
emp2 = Empleado("Ana Gomez", 3500, "87654321B")
gerente1 = Gerente("Carlos Ruiz", 5000, "11223344C", "Ventas")

print(emp1.detalles())
print(emp2.detalles())
print(gerente1.detalles())
print("Salario medio de empleados:", Empleado.calcular_salario_medio())

nuevo_salario = gerente1.descuento_sueldo()
print(f"Nuevo salario del gerente después del descuento: {nuevo_salario}")

impuesto_gerente = Gerente.impuesto(gerente1.salario)
print(f"Impuesto sobre el salario del gerente: {impuesto_gerente}")