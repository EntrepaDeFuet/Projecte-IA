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

        self.presupost = 1_000_000_000 #Presupost Inicial.
        self.accions = {}
        self.initAccions()

    def initAccions(self):

        pujarImpostosEmpresa = accio(0,"pujarImpostosEmpresa")
        self.accions[pujarImpostosEmpresa.retornaNom()] = pujarImpostosEmpresa

        baixarImpostosEmpresa = accio(0,"baixarImpostosEmpresa")
        self.accions[baixarImpostosEmpresa.retornaNom()] = baixarImpostosEmpresa

        pujarImpostosPoblacio = accio(0,"pujarImpostosPoblacio")
        self.accions[pujarImpostosPoblacio.retornaNom()] = pujarImpostosPoblacio

        baixarImpostosPoblacio = accio(0,"baixarImpostosPoblacio")
        self.accions[baixarImpostosPoblacio.retornaNom()] = baixarImpostosPoblacio   
        
        construirHabitatgePublic = accio(1_000_000_000,"construirHabitatgePublic") #10.000 pisos, Cost Elevat
        self.accions[construirHabitatgePublic.retornaNom()] = construirHabitatgePublic   

        noIntervencio = accio(0,"noIntervencio")
        self.accions[noIntervencio.retornaNom()] = noIntervencio 

        invertirObraPrivada = accio(500_000_000,"invertirObraPrivada") #Puja artificialment el rate de construccio dels fons voltors.
        self.accions[invertirObraPrivada.retornaNom()] = invertirObraPrivada   

        topallDeLloguers = accio(0,"topallDeLloguers") #Disminueix el Cost mitja d'habitabilitat però disminueix el rate.
        self.accions[topallDeLloguers.retornaNom()] = topallDeLloguers

        ajudesLloguer = accio(500_000_000,"ajudesLloguer")  #Disminueix directament el Cost mitja d'habitabilitat.
        self.accions[ajudesLloguer.retornaNom()] = ajudesLloguer  

        construccioAlbergs = accio(250_000_000,"construccioAlbergs") #Disminueix la quantitat de sensellars.
        self.accions[construccioAlbergs.retornaNom()] = construccioAlbergs

        pujarElSouMinim = accio(0, "pujarElSouMinim") #Augmenta una mica el sou dels treballadors
        self.accions[pujarElSouMinim.retornaNom()] = pujarElSouMinim

        #Es poden afegir més?

    def potFerAccio(self, accio):

        return accio.esFactible(self.presupost)

    def retornaAccions(self):

        resultat = []

        for accio in self.accions.values():
            if self.potFerAccio(accio):
                resultat.append(accio.retornaNom())

        return tuple(resultat)

    def accioFeta(self,nom_accio):
        self.presupost -= self.accions[nom_accio].retornaCost()

    def aprovarPresupostos(self, recapte):
        #De moment tot allò recaptat s'aplica com a presupost, després caldrà implementar
        #que se n'agafi una porció aleatoria.
        self.presupost += recapte