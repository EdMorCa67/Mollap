


class Target:
    def execucio(self, usuario: str):
        pass



class Vehicle(Target):
    def execucio(self, usuario: str):
        print(f"Puerta abierta {usuario}!")

class Filtre:
    def execucio(self, usuario:str):
        pass

class Autentificacio(Filtre):
    def execucio(self, usuario:str):
        print(f"Autenticación OK para {usuario}!")

class Autorización(Filtre):
    def execucio(self, usuario:str):
        print(f"Autorizacion OK para {usuario}!")



