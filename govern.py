from accio import accio


class govern():

    """
    Atributs:
        - arques: Diners totals dels que disposa l'estat.
        - accions: diccionari d'accions de les que disposa l'estat (String -> acció).

    Mètodes:
        - initAccions: Inicialitza les accions determinades.
        - potFerAccio: Donada una acció, retorn si la pot duur a terme amb el actual presupost.
        - retornaAccions: Retorna les accions possibles donat l'estat del govern i a partir de l'informació que obtè de l'estat.
        - accioFeta: Resta del presupost el cost d'una acció.
        - aprovarPresupostos: Augmenta el presupost en vivenda en una quantitat determinada a partir del recaptat.
    
    """

    def __init__(self):

        self.presupost = 1_000_000_000
        self.accions = {}

    def initAccions(self):

        accio1 = accio(10_000,"accio1")
        self.accions[accio1.retornaNom()] = accio1

        accio2 = accio(20_000,"accio4")
        self.accions[accio2.retornaNom()] = accio2   
    
        accio3 = accio(15_000,"accio3")
        self.accions[accio3.retornaNom()] = accio3   

        accio4 = accio(25_000,"accio4")
        self.accions[accio4.retornaNom()] = accio4

    def potFerAccio(self, accio):

        return accio.esFactible(self.presupost)

    def retornaAccions(self):

        resultat = []

        for accio in self.accions.values():
            if self.potFerAccio(accio):
                resultat.append(accio.retornaNom())

        return tuple(resultat)

    def accioFeta(self,nom_accio):
        self.presupost -= accio[nom_accio].retornaCost

    def aprovarPresupostos(self, recapte):
        #De moment tot allò recaptat s'aplica com a presupost, després caldrà implementar
        #que se n'agafi una porció aleatoria.
        self.presupost += recapte