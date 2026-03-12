# Clase base Persona
class Persona:
    def __init__(self, dni, nome):
        self.dni = dni
        self.nome = nome

    def aCadea(self):
        return f"DNI: {self.dni}, Nome: {self.nome}"


# Clase Socio
class Socio(Persona):
    def __init__(self, dni, nome, direccion, provincia, data_alta, cuota):
        super().__init__(dni, nome)
        self.direccion = direccion
        self.provincia = provincia
        self.data_alta = data_alta
        self.cuota = cuota

    def aCadea(self):
        return f"Socio -> {super().aCadea()}, Dirección: {self.direccion}, Provincia: {self.provincia}, Data alta: {self.data_alta}, Cuota: {self.cuota}€"

    def gastosIngresos(self):
        return self.cuota   # ingreso para la asociación


# Clase Traballador
class Traballador(Persona):
    def __init__(self, dni, nome, data_ingreso):
        super().__init__(dni, nome)
        self.data_ingreso = data_ingreso

    def aCadea(self):
        return f"{super().aCadea()}, Data ingreso: {self.data_ingreso}"


# Clase Asalariado
class Asalariado(Traballador):
    def __init__(self, dni, nome, data_ingreso, soldo, cargo, seg_social, irpf):
        super().__init__(dni, nome, data_ingreso)
        self.soldo = soldo
        self.cargo = cargo
        self.seg_social = seg_social
        self.irpf = irpf

    def aCadea(self):
        return f"Asalariado -> {super().aCadea()}, Cargo: {self.cargo}, Soldo: {self.soldo}€, SS: {self.seg_social}%, IRPF: {self.irpf}%"

    def gastosIngresos(self):
        return -(self.soldo * 1.15)   # gasto (negativo)


# Clase Voluntario
class Voluntario(Traballador):
    def __init__(self, dni, nome, data_ingreso, idade, profesion, horas):
        super().__init__(dni, nome, data_ingreso)
        self.idade = idade
        self.profesion = profesion
        self.horas = horas

    def aCadea(self):
        return f"Voluntario -> {super().aCadea()}, Idade: {self.idade}, Profesión: {self.profesion}, Horas: {self.horas}"

    def gastosIngresos(self):
        return -3   # gasto mensual del seguro


# Ejemplo de uso
s1 = Socio("12345678A", "Ana", "Rua Vigo 10", "Pontevedra", "01/01/2020", 25)
a1 = Asalariado("87654321B", "Luis", "10/03/2021", 1500, "Administrador", 6, 15)
v1 = Voluntario("45678912C", "Marta", "05/05/2022", 30, "Enfermeira", 20)

print(s1.aCadea())
print("Ingreso/Gasto:", s1.gastosIngresos())

print(a1.aCadea())
print("Ingreso/Gasto:", a1.gastosIngresos())

print(v1.aCadea())
print("Ingreso/Gasto:", v1.gastosIngresos())