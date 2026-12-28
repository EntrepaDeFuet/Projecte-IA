from poblacio import poblacio
from fonsInversio import fonsInversio as fons

class mercat():

    """
    mercat: Aquesta classe s'inicialitza cada cop utilitzan com a paràmetres dades extretes del entorn, del joc i del govern.
    Qui disposa i calcula d'aquest objecte és el joc. Aquesta classe és invisible per la resta de classes.

    Atributs:
        poblacio: Conté dades sobre la població.
        fons: Conté dades sobre el fons d'inversió.
        habitatges: nombre d'habitatges disponibles.
        costHabitabilitatMitja: -
        imp_poblacio: impostos a la classe treballadora.
        imp_empresa: impostos a les empreses immobiliaries/fons voltors.
    Mètodes:
        produirAccio: Donat el nom d'una acció en string provoca un canvi en el mercat immobiliari.
        retornaEstatMercat: Retorna una tupla que conté l'estat del mercat.
        retornaImpostos: Donat un estat
        accioConcreta: A partir de l'string d'entrada dins un switch realitza els canvis de paràmetres necessàris.
        recalcularCostHabitabilitatMitja: Fa el que diu el nom.
        retornaRecompensa: Retorna la recompensa del mercat actual.
    """

    def __init__(self):
        #Atributs i paràmetres d'exemple
        
        self.fonsInversio = fons()
        self.habitatges = 27_100_000    
        self.costHabitabilitatMitja = 1_100
        self.imp_poblacio = 0.1
        self.imp_empresa = 0.3
        self.poblacio = poblacio(self.costHabitabilitatMitja,self.habitatges, self.imp_poblacio)
        
    def produirAccio(self,nom_accio):

        self.accioConcreta(nom_accio)

        self.poblacio.cicleEventual(self.imp_poblacio, self.costHabitabilitatMitja, self.habitatges)

        self.habitatges = self.habitatges - self.fonsInversio.immobles
        self.fonsInversio.exerciciFiscal(self.costHabitabilitatMitja)
        self.habitatges += self.fonsInversio.immobles

        self.recalcularCostHabitabilitatMitja()

        return self.retornaImpostos(self.imp_poblacio, self.imp_empresa)

    def retornaEstatMercat(self):

        return (self.poblacio.retornaEstatPoblacio(), self.fonsInversio.retornaEstatFons())
    
    def retornaImpostos(self,imp_poblacio, imp_empresa):
        #El 0.1 i el 0.3 són d'exemple. Més endavant es pot fer una taula d'impostos en funció de la quantitat.
        #D'aquesta manera el govern pot pujar els impostos o el que sigui. 
        return self.poblacio.retornaImpostos(imp_poblacio) + self.fonsInversio.retornaImpostos(imp_empresa)
    
    def recalcularCostHabitabilitatMitja(self):
        multiplicador = self.poblacio.personesPerHabitatge/3

        if multiplicador > 1:
            multiplicador = 0.027*multiplicador
        else:
            multiplicador = 0.027

        self.costHabitabilitatMitja = self.costHabitabilitatMitja *(1+multiplicador)

    
    #S'ha fet el que s'ha pogut pero ha acabat sent bastant wordy
    def accioConcreta(self, nom_accio):

        if nom_accio == "pujarImpostosEmpresa":
            if self.imp_empresa < 0.925:
                self.imp_empresa += 0.05

        elif nom_accio == "baixarImpostosEmpresa":
            if self.imp_empresa > 0.05:
                self.imp_empresa -= 0.05
        elif nom_accio == "pujarImpostosPoblacio":
            if self.imp_empresa < 0.925:
                self.imp_poblacio += 0.025
        elif nom_accio == "baixarImpostosPoblacio":
            if self.imp_poblacio > 0.025:
                self.imp_poblacio -= 0.025
        elif nom_accio == "invertirObraPrivada":
            self.fonsInversio.rate += 20_000
        elif nom_accio == "topallDeLloguers":
            self.costHabitabilitatMitja = self.costHabitabilitatMitja *(0.9)
            if self.fonsInversio.rate > 10_000:
                self.fonsInversio.rate -= 10_000
        elif nom_accio == "construirHabitatgePublic":
            self.habitatges +=  10_000
            self.costHabitabilitatMitja = self.costHabitabilitatMitja *(0.95)
        elif nom_accio == "ajudesLloguer":
            self.costHabitabilitatMitja = self.costHabitabilitatMitja*(0.9)
        elif nom_accio == "construccioAlbergs":
            self.poblacio.actualitzacioArtificialSenseLlar()
        elif nom_accio == "pujarElSouMinim":
            self.poblacio.souMitjaTreballadorBrut = self.poblacio.souMitjaTreballadorBrut * 1.1

    def retornaRecompensa(self):

        recompensa = 0
        recompensa -= self.poblacio.malestar
        recompensa -= (1 - (self.fonsInversio.rate/80_000))

        return recompensa
        