from poblacio import poblacio
from fonsInversio import fonsInversio as fons

class mercat():

    """
    mercat: Aquesta classe s'inicialitza cada cop utilitzan com a paràmetres dades extretes del entorn, del joc i del govern.
    Qui disposa i calcula d'aquest objecte és el joc. Aquesta classe és invisible per la resta de classes.

    TINC PLANS PER AIXÒ
    Atributs:
        poblacio: Conté dades sobre la població.
        fons: Conté dades sobre el fons d'inversió.
    Mètodes:
        produirAccio: Donat el nom d'una acció en string provoca un canvi en el mercat immobiliari.
        retornaEstatMercat: Retorna una tupla que conté l'estat del mercat.
        retornaImpostos: Donat un estat
    """

    def __init__(self):
        #Atributs i paràmetres d'exemple
        self.poblacio = poblacio()
        self.fonsInversio = fons()
        self.habitatges = 27_100_000    
        self.costHabitabilitatMitja = 1_100
        
    def produirAccio(self,nom_accio,imp_poblacio, imp_empresa):

        print("de moment no fa res")

        return self.retornaImpostos(imp_poblacio, imp_empresa)

    def retornaEstatMercat(self):
        #Això és més o menys correcte. Cal afinar.
        return (self.poblacio.retornaEstatPoblacio(), self.fonsInversio.retornaEstatFons())
    
    def retornaImpostos(self,imp_poblacio, imp_empresa):
        #El 0.1 i el 0.3 són d'exemple. Més endavant es pot fer una taula d'impostos en funció de la quantitat.
        #D'aquesta manera el govern pot pujar els impostos o el que sigui. 
        return self.poblacio.retornaImpostos(imp_poblacio) + self.fonsInversio.retornaImpostos(imp_empresa)
    
    def retornaRecompensa(self):
        #Falta implementar
        return 3