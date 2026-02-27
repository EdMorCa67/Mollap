


class Target():
    def execucio(self, usuario: str):
        pass



class vehiculo(Target):
    def execucio(self, usuario: str):
        print("Puerta abierta" + " " + usuario + "!")



class Filtre():
       def execucio(self, usuario:str):
        pass

class Autentificacio(Filtre):
    def execucio(self, usuario:str):
        print("Autentificación OK para" + usuario )

class Autorización(Filtre):
    def execucio(self, usuario:str):
        print(f"Autorizacion OK para {usuario}!")


class Tasques(Target, Filtre):

    def __init__(self):
        self.filtres = []
        self.target = None


    def getTasques(self):
        return self.getTasques


    def afegirTasca(self, Filtre):
        self.Filtres.append(getTasques)

    def SetTarget(self, Target):
        self.Target = Target

    def execucio(self, usuario: str):
        for filtre in self.filtres:
            filtre.execucio(usuario)
        if self.target:
            self.target.execucio(usuario)



