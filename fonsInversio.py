import random
import math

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
        apujaRate: Apuja la quantitat de construccions anuals.
        disminueixRate: Disminueix la quantitat de construccions anuals.
        construeixOficines: Converteix immobles en oficines.
        triaEstrategia: Escull una de les estrategies i la duu a terme.
        exerciciFiscal: Duu a terme una estrategia, construeix, afegeix increment.

    """
    def __init__(self):
        #són nombres d'exemple.
        self.capital = 1_000_000_000_000
        self.rate = 80_000
        self.increment = 0
        self.immobles = 7_317_000
        self.oficines = 0
        self.preuOficines = 1_300

    def retornaEstatFons(self):
        rate_relatiu = math.floor((self.rate/ 80_000)*100)
        percent_oficines = math.floor((self.oficines/(self.immobles+self.oficines))*100)
        return (rate_relatiu,percent_oficines)
    
    def retornaImpostos(self, percentatge):
        retorn = percentatge * self.increment
        self.increment = self.increment - retorn
        self.capital += self.increment
        self.increment = 0
        return retorn
    
    def apujaRate(self):

        aleatori = random.uniform(0.1, 0.3)
        self.rate = math.floor( self.rate + (self.rate*aleatori) )

    def disminueixRate(self):

        aleatori = random.uniform(0.1, 0.3)
        self.rate = math.floor( self.rate - (self.rate*aleatori) )

    def construeixOficines(self):
        aleatori = random.uniform(0.05, 0.2)
        oficinesNoves = math.floor(self.immobles*aleatori)
        self.immobles -= oficinesNoves
        self.oficines+= oficinesNoves

    def triaEstrategia(self):
        aleatori = random.randint(1,3)
        if aleatori == 1:
            self.apujaRate()
        elif aleatori == 2:
            self.disminueixRate()
        elif aleatori == 3:
            self.construeixOficines()

    def exerciciFiscal(self, costHabitabilitatMitja):

        self.triaEstrategia()
        #un bloc de 10 vivendes costa aproximadament 1.8M d'€
        while((self.rate/10)*1_800_000 > self.capital):
            self.disminueixRate()

        self.capital = self.capital - (self.rate/10)*1_800_000

        self.increment = self.immobles * costHabitabilitatMitja + self.oficines * self.preuOficines


    