class fonsInversio():

    """
    Cal definir.
    Atributs:

    Mètodes:
        retornaEstatFons: Retorna una tupla amb l'estat del fons.
        retornaImpostos: Retorna una part de l'obtingut després d'una acció. A més incrementa el capital.
    """
    def __init__(self):
        #són nombres d'exemple.
        self.capital = 100000
        self.increment = 0
        self.immobles = 0

    def retornaEstatFons(self):
        #Completament inventat. Cal arreglar després.
        return (1,2,4)
    
    def retornaImpostos(self, percentatge):
        retorn = percentatge * self.increment
        self.increment = self.increment - retorn
        self.capital += self.increment
        return retorn
    
    