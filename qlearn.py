from joc import joc
import math
import random

class qlearn():
    """
    Atributs:
        - joc: Unitat on es produeixen els estats i els intercanvis entre actor i ambient.
        - Qtable: diccionari on s'enregistra els estats i les accions amb la recompensa acumulada.
        - accions: Diccionari d'accions donat un estat
        - alpha: learning rate
        - gamma: Importancia de recompenses a futur respecte recompenses immediates
        - temperatura: Exploracio del softmax com mes alta mes aleatoria
        - temperaturaMinima: Exploracio minima del softmax
        - decreixament: Multiplicacio per la temperatura per anar baixant la exploracio aleatoria
        - anysEpisodi: Numero d'accions d'un episodi
        - malestarMaxim: si el malestar supera aixo el govern cau
        - intervalMalestar, intervalRate, intervalOficines: Dividim amb intervals per reduir la taulaQ i els estats
        - Historial: llista de les recompenses totals dels episodis per ajudar amb la recoleccio de dades

        
    Mètodes:
        - reiniciaJoc: Començar una partida nova
        - calcularInterval: Retorna en quin interval esta un valor
        - obtenirEstat: Retorna l'estat actual amb els intervals
        - inicialitzaQtable: S'inicialitza un estat amb les seves possibles accions a Qtable.
        - inicialitzaEstat_Accions: Per mitjà d'un estat s'atribueixen les accions al diccionari.
        - actualitzaEstat_Qtable: Per mitjà d'un estat i una acció s'actualitza el valor de Qtable.
        - obtenirRecompensa: S'extreu la recompensa de l'estat actual.
        - governCaigut: Si el malestar ha superat el maxim retorna True
        - obtenirDelta: es calcula el valor delta actual.
        - softmax: A partir d'un estat pren una decisió calculant probabilitats amb l'algorisme softmax.
        - ferMoviment: fa el canvi d'estat des d'un estat anterior a un de nou amb una acció, calcula delta i actualitza Qtable.
        - ferFinsFinalEpisodi: crida en loop la funció de fer moviment fins que finalitza l'episodi
        - train: Fa episodis fins que l'algorisme es dona per acabat.
        - avalua: Juga partides sense aprendre i retorna la recompensa mitjana
        - play: Juga una partida amb el que s'ha apres i ho escriu en la pantalla
        
    """

    def __init__(self, alpha=0.1, gamma=0.9, temperatura=5.0, temperaturaMinima=0.05, decreixament=0.9995,
             anysEpisodi=15, malestarMaxim=4,
             intervalsMalestar=(50, 75, 100, 125, 150, 200, 250, 300, 400, 600),
             intervalsRate=(25, 50, 100, 150, 200, 400),
             intervalsOficines=(20, 40, 60)):

        self.joc = joc()
        self.Qtable = {}
        self.accions = {}

        self.alpha = alpha
        self.gamma = gamma    #Aixo ja ho modificarem com calgui
        self.temperatura = temperatura
        self.temperaturaMinima = temperaturaMinima
        self.decreixament = decreixament  #Aquestes tres variables serveixen com a epsilon per al greedy pero amb el softmax

        self.anysEpisodi = anysEpisodi
        self.malestarMaxim = malestarMaxim

        self.intervalsMalestar = intervalsMalestar
        self.intervalsRate = intervalsRate
        self.intervalsOficines = intervalsOficines
        self.historial = []
        

    def reiniciaJoc(self):
        self.joc = joc()

    def calcularInterval(self, valor, intervals):
        #Per rediuir la taula d'estats i Qtable, utilitzem intervals
        #Aixo calcula en quin interval esta situat.
        numInterval = 0
        for tall in intervals:
            if valor >= tall:
                numInterval+=1

        return numInterval

    def obtenirEstat(self):
        #Passem el estat del joc i el reduim a interval, si el estat es nou
        #  el posem en les taules d'accions i Qtable
        accions, estatMercat = self.joc.retornaEstat()
        malestar, estatFons = estatMercat
        rate, oficines = estatFons

        malestar = self.calcularInterval(malestar, self.intervalsMalestar)
        rate = self.calcularInterval(rate, self.intervalsRate)
        oficines = self.calcularInterval(oficines, self.intervalsOficines)

        estat = (accions, malestar, rate, oficines)

        if estat not in self.Qtable:
            self.inicialitzarEstat_Accions(estat)
            self.inicialitzarEstat_Qtable(estat)

        return estat

    def inicialitzarEstat_Accions(self, estat):
        #Posar nou estat en la taula d'accions 
        self.accions[estat] = estat[0]

    def inicialitzarEstat_Qtable(self, estat):
        #Posar nou estat a la Qtable
        self.Qtable[estat] = {}

        for nom_accio in self.accions[estat]:
            self.Qtable[estat][nom_accio] = 0

    def actualitzarQtable(self, estat, nom_accio, delta):
        #Posar valor de l'estat i accio a la Qtable
        self.Qtable[estat][nom_accio] += self.alpha * delta

    def obtenirRecompensa(self):
        return self.joc.retornaRecompensaActual()
    
    def governCaigut(self):
        #Si el malestar supera el valor maxim el govern cau
        return self.joc.mercat.poblacio.malestar > self.malestarMaxim   #Variable fea

    def obtenirDelta(self, estat, nom_accio, recompensa, estatNou):
        #Calcul de la Delta per el valor de la Qtable
        #Si el govern cau, el delta es -100 per defecte
        if self.governCaigut():
            objectiu = -1000

        else:
            objectiu = recompensa + self.gamma * max(self.Qtable[estatNou].values())
        
        return objectiu - self.Qtable[estat][nom_accio]

    def softmax(self, estat):
        #Utilitzant un algorisme softmax per veure quin moviment fem
        #Utilitza pessos per a cada accio i randomitza la elecio depenent d'aquets pesos
        accionsActuals = self.accions[estat]
        maxim = max(self.Qtable[estat].values())
        pesos = []

        for nom_accio in accionsActuals:
            valor = self.Qtable[estat][nom_accio] - maxim
            pesos.append(math.exp(valor/self.temperatura))

        return random.choices(accionsActuals, pesos)[0]

    def millorAccio(self, estat):
        #Escollir la millor accio de les accions possibles amb el estat actual
        millor = None

        for nom_accio in self.accions[estat]:
            if millor is None or self.Qtable[estat][nom_accio] > self.Qtable[estat][millor]:
                millor = nom_accio

        return millor

    def ferMoviment(self, estat):
        #Fem al moviment, actualitzem el estat i accio, 
        # calculem delta i actualitzem la Qtable
        nom_accio = self.softmax(estat)
        self.joc.efectuaAccio(nom_accio)

        recompensa = self.obtenirRecompensa()
        estatNou = self.obtenirEstat()

        delta = self.obtenirDelta(estat, nom_accio, recompensa, estatNou)
        self.actualitzarQtable(estat, nom_accio, delta)

        return estatNou

    def ferFinsFinalEpisodi(self):

        self.reiniciaJoc()
        estat = self.obtenirEstat()
        recompensaTotal = 0
        any = 0

        while any < self.anysEpisodi and not self.governCaigut():
            estat = self.ferMoviment(estat)
            recompensaTotal += self.obtenirRecompensa()
            any += 1

        self.historial.append(recompensaTotal)
        return recompensaTotal

    def train(self):
        #Cada 2_000 episodis es mira la recompensa mitjana. Quan ja no s'explora i la mitjana
        #no millora en més de 0.5 es dona per acabat. Com a molt es fan 30_000 episodis.
        episodi = 0
        suma = 0
        mitjanaAnterior = None
        acabat = False

        while episodi < 30_000 and not acabat:

            explorant = self.temperatura > self.temperaturaMinima

            suma += self.ferFinsFinalEpisodi()
            self.temperatura = max(self.temperaturaMinima, self.temperatura*self.decreixament)
            episodi += 1

            if episodi % 2_000 == 0:
                mitjana = suma/2_000
                suma = 0
                print("Episodi", episodi, "recompensa mitjana", round(mitjana, 2), "temperatura", round(self.temperatura, 3))

                if not explorant:
                    if mitjanaAnterior is not None and mitjana - mitjanaAnterior < 0.5:
                        acabat = True
                    mitjanaAnterior = mitjana

    def avalua(self, politica):
        #Politica "apresa" o "aleatoria" o alguna accio que hagi fet el qlarn

        recompensaTotal = 0

        for partida in range(1_000):
            self.reiniciaJoc()
            any = 0

            while any < self.anysEpisodi and not self.governCaigut():
                estat = self.obtenirEstat()

                if politica =="apresa":
                    nom_accio = self.millorAccio(estat)
                elif politica == "aleatoria":
                    nom_accio = random.choice(self.accions[estat])
                elif politica in self.accions[estat]:
                    nom_accio = politica
                else:
                    nom_accio = "noIntervencio"

                self.joc.efectuaAccio(nom_accio)
                recompensaTotal += self.obtenirRecompensa()
                any+=1

        return recompensaTotal/1_000

    def play(self):
    
            self.reiniciaJoc()
            any = 0
    
            while any < self.anysEpisodi and not self.governCaigut():
    
                nom_accio = self.millorAccio(self.obtenirEstat())
                self.joc.efectuaAccio(nom_accio)
                any += 1
    
                print("Any", any, nom_accio, "recompensa", round(self.obtenirRecompensa(), 2))
