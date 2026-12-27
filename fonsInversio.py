class fonsInversio():

    """
    
    Atributs:
        capital: Quantitat de diners líquids dels que disposa el fons.
        rate: Quantitat de vivendes privades que construeix l'any.
        immobles: Quantitat d'immobles dels que el fons consta
        oficines: Quantitat d'oficines dels que el fons consta.

    Mètodes:
        retornaEstatFons: Retorna una tupla amb l'estat del fons.
        retornaImpostos: Retorna una part de l'obtingut després d'una acció. A més incrementa el capital.
    """
    def __init__(self):
        #són nombres d'exemple.
        self.capital = 1_000_000_000_000
        self.rate = 80_000
        self.increment = 0
        self.immobles = 7_317_000
        self.oficines = 0
        self.preuOficines = 1_000

    def retornaEstatFons(self):
        #Completament inventat. Cal arreglar després.
        return (1,2,4)
    
    def retornaImpostos(self, percentatge):
        retorn = percentatge * self.increment
        self.increment = self.increment - retorn
        self.capital += self.increment
        return retorn
    
    