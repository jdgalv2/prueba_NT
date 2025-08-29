


class primeros_numeros:
    lista = []
    def __init__(self):
        self.lista = list(range(1,100))

    def extract(self,numero):
        if numero < 1 or numero > 100 :
            print("numero invalido")
            return
        
        self.lista.remove(numero)
        print(f"numero {numero} extraido")

    def calcular_numero_extraido(self):
        for i in range(1,100):
            if i not in self.lista:
                print(f"numero {i} faltante")



