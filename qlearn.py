from joc import joc

class qlearn():
    """
    Atributs:
        - joc: Unitat on es produeixen els estats i els intercanvis entre actor i ambient.
        - Qtable: diccionari on s'enregistra els estats i les accions amb la recompensa acumulada.
        - accionsPossibles: Diccionari d'accions donat un estat
        - alpha: learning rate
        
    Mètodes:
        - inicialitzaQtable: S'inicialitza un estat amb les seves possibles accions a Qtable.
        - inicialitzaAccions: Per mitjà d'un estat s'atribueixen les accions al diccionari.
        - actualitzaQtable: Per mitjà d'un estat i una acció s'actualitza el valor de Qtable.
        - obtindreRecompensa: S'extreu la recompensa de l'estat actual.
        - obtindreDelta: es calcula el valor delta actual.
        - softmax: A partir d'un estat pren una decisió calculant probabilitats amb l'algorisme softmax.
        - ferMoviment: fa el canvi d'estat des d'un estat anterior a un de nou amb una acció, calcula delta i actualitza Qtable.
        - ferFinsFinalEpisodi: crida en loop la funció de fer moviment fins que finalitza l'episodi
        - train: Fa episodis fins que l'algorisme es dona per acabat.
        
    NOTA: Recordeu que caldrà afegir més coses
    """

    def __init__(self):

        self.joc = joc()
        self.Qtable = {}
        self.accions = {}

        self.alpha = 0.1
        self.gamma = 0.9    #Aixo ja ho modificarem com calgui
        self.temperatura = 5.0
        self.temperaturaMinima = 0.05
        self.decreixament = 0.9995  #Aquestes tres variables serveixen com a epsilon per al greedy pero amb el softmax

        self.anysEpisodi = 30
        self.malestarMaxim = 10 #So se si aixo cal que estigui aqui, pero el poso per si de cas

        self.intervalsMalestar = (50, 75, 100, 125, 150, 200, 250, 300, 400, 600)
        self.intervalsRate = (25, 50, 100, 150, 200, 400)
        self.intervalsOficines = (20, 40, 60)
        

    def reinicaJoc(self):
        self.joc = joc()

    def calcularInterval(self, valor, intervals):
        numInterval = 0
        for tall in intervals:
            if valor >= tall:
                numInterval+=1

        return numInterval

    def obtenirEstat(self):
        accions, estatMercat = self.joc.retornaEstat()
        malestar, estatFons = estatMercat
        rate, oficines = estatFons

        malestar = self.calcularInterval(malestar, self.intervalsMalestar)
        rate = self.calcularInterval(rate, self.intervalsRate)
        oficines = self.calcularInterval(oficines, self.intervalsOficines)

        estat = (accions, malestar, rate, oficines)

        if estat not in self.Qtable:
            self.inicialitzarAccions(estat)
            self.inicialitzarQtable(estat)

        return estat

    def inicialitzarEstat_Accions(self, estat):

        self.accions[estat] = estat[0]

    def inicialitzarEstat_Qtable(self, estat):
        self.Qtable[estat] = {}

        for nom_accio in self.accions[estat]:
            self.Qtable[estat][nom_accio] = 0

    def actualitzarQtable(self, estat, nom_accio, delta):
        self.Qtable[estat][nom_accio] += self.alpha * delta

    def obtindreRecompensa(self):
        return self.joc.retornaRecompensaActual()