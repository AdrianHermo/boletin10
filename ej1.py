# Clase base
class Inmoble:
    def __init__(self, rua, numero, localidade, prezo):
        self.rua = rua
        self.numero = numero
        self.localidade = localidade
        self.prezo = prezo

    def mostrar(self):
        return f"Rúa: {self.rua}, Número: {self.numero}, Localidade: {self.localidade}, Prezo: {self.prezo}€"


# Clase Garaxe
class Garaxe(Inmoble):
    def __init__(self, rua, numero, localidade, ancho, longo, num_praza, prezo, trasteiro=False, adega=False):
        super().__init__(rua, numero, localidade, prezo)
        self.ancho = ancho
        self.longo = longo
        self.num_praza = num_praza
        self.trasteiro = trasteiro
        self.adega = adega

    def mostrar(self):
        return f"Garaxe -> {super().mostrar()}, Praza: {self.num_praza}, Ancho: {self.ancho}, Longo: {self.longo}, Trasteiro: {self.trasteiro}, Adega: {self.adega}"

    def ganancia(self, tipo):
        if tipo == "venda":
            return self.prezo * 0.03
        elif tipo == "aluguer":
            return self.prezo


# Clase Local Comercial
class LocalComercial(Inmoble):
    def __init__(self, rua, numero, portal, piso, localidade, metros, prezo, acondicionado, fachada, entrada_mercadorias, observacions):
        super().__init__(rua, numero, localidade, prezo)
        self.portal = portal
        self.piso = piso
        self.metros = metros
        self.acondicionado = acondicionado
        self.fachada = fachada
        self.entrada_mercadorias = entrada_mercadorias
        self.observacions = observacions

    def mostrar(self):
        return f"Local -> {super().mostrar()}, Portal: {self.portal}, Piso: {self.piso}, Metros: {self.metros}, Observacións: {self.observacions}"

    def ganancia(self, tipo):
        if tipo == "venda":
            return self.prezo * 0.02
        elif tipo == "aluguer":
            return self.prezo


# Clase Vivenda
class Vivenda(Inmoble):
    def __init__(self, rua, numero, portal, piso, localidade, habitacions, prezo, garaxe, trasteiro, adega, observacions):
        super().__init__(rua, numero, localidade, prezo)
        self.portal = portal
        self.piso = piso
        self.habitacions = habitacions
        self.garaxe = garaxe
        self.trasteiro = trasteiro
        self.adega = adega
        self.observacions = observacions

    def mostrar(self):
        return f"Vivenda -> {super().mostrar()}, Habitacions: {self.habitacions}, Garaxe: {self.garaxe}, Trasteiro: {self.trasteiro}, Adega: {self.adega}, Observacións: {self.observacions}"

    def ganancia(self, tipo):
        if tipo == "venda":
            return self.prezo * 0.02
        elif tipo == "aluguer":
            return self.prezo


# Exemplo de uso
garaxe1 = Garaxe("Rúa Galicia", 10, "Vigo", 2.5, 5, 12, 15000, True, False)
local1 = LocalComercial("Rúa Urzaiz", 20, "A", 1, "Vigo", 80, 120000, True, True, True, "Boa situación")
vivenda1 = Vivenda("Rúa Colón", 5, "B", 3, "Vigo", 3, 200000, True, True, False, "Reformada")

print(garaxe1.mostrar())
print("Ganancia venda:", garaxe1.ganancia("venda"))

print(local1.mostrar())
print("Ganancia aluguer:", local1.ganancia("aluguer"))

print(vivenda1.mostrar())
print("Ganancia venda:", vivenda1.ganancia("venda"))