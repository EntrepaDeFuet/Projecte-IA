import math
import random

class poblacio():
    """
    WIP

    Atributs:
        poblacio: Poblacio total
        personesPerHabitatge: -
        personesSenseLlar: -
        souMitjaTreballador: -
        Malestar: Càlcul fet a partir del sou mitja, el cost de la vivenda, les persones per habitatge i el nombre de sense llars.

    Mètodes:
        retornaEstatPoblacio: Retorna l'estat actual de la població.
        actualitzaMalestar: A partir de les dades actuals actualitza el malestar de la poblacio.
        actualitzarPersonesPerHabitatge: Retorna el maxim entre el quocient de persones i habitatges
            i el nombre de persones calgudes per pagar un pis de manera cómode.
        eventEmigració: disminueix la població total en funció del malestar i un factor aleatori.
        eventImmigració: El fenòmen contrari al de dalt.
        actualitzarSenseLlar: Càlcul per veure si el nombre de sense llars augmenta o disminueix.
        actualitzacioArtificialSenseLlar: Es disminueix el nombre de sense llar després de la construcció d'albergs.
        retornaDiesVaga: Retorna Quants dies de vaga hi ha hagut aquest any.

        (No s'ha afegit estadística de natalitat/mortalitat s'ha decidit que la natalitat compensa la mortalitat.
        S'ha fet per tal d'estalviar complexitat al problema. La natalitat i la mortalitat pot ser degut a causa d'events
        i això fa que apareguin nous casos a tractar augmentant la complexitat del codi fet que es vol evitar.)
        """

    def __init__(self, costHabitabilitatMitja, vivendesDisponibles,imp_poblacio):
        #Són dades d'exemple, no són definitives.
        self.poblacio = 49_935_642 #Més
        self.souMitjaTreballadorBrut = 1300
        self.souMitjaTreballador = 0
        self.actualitzarSouMitja(imp_poblacio)
        self.personesPerHabitatge = 0 #En Mitja
        self.actualitzarPersonesPerHabitatge(vivendesDisponibles)
        self.personesSenseLlar = 20_000 # Per definir.
        self.malestar = 0
        self.actualitzarMalestar(costHabitabilitatMitja)

    def retornaEstatPoblacio(self):
        #Malestar sorprenentment ja reflecteix l'estat de la poblacio!
        #Per tal de reduir el nombre d'estats possibles es fa servir el tant per cent.
        return math.floor(100*self.malestar)
        
    
    def actualitzarPersonesPerHabitatge(self, costHabitabilitatMitja, vivendesDisponibles):
        primer = math.ceil(poblacio/vivendesDisponibles)
        segon = math.ceil(costHabitabilitatMitja/(0.35 * self.souMitjaTreballador))
        self.personesPerHabitatge = max(primer, segon)

    def actualitzarMalestar(self, costHabitabilitatMitja):

        malestarEsforc = costHabitabilitatMitja/self.souMitjaTreballador
        malestarPersonesPerHabitatge = ((self.personesPerHabitatge/3) -1)*2
        malestarSensellar = (self.personesSenseLlar/self.poblacio)*10

        self.malestar = malestarSensellar + malestarEsforc + malestarPersonesPerHabitatge


    def eventEmigracio(self):

        if self.malestar > 1:
            valor =random.randint(1.75, 2.5)
        else:
            aleatori = random.randint(1, 10)

            if aleatori < 4:
                valor = random.randint(0.25, 1.0)
            elif aleatori < 8:
                valor = random.randint(1.0, 1.75)
            elif aleatori <= 10:
                valor = random.randint(1.74, 2.5)
        valor = valor * 0.01
        self.poblacio = self.poblacio - self.poblacio*valor

    def eventImmigracio(self):

        if self.malestar > 1:
            valor =random.randint(0,0.5)
        else:
            aleatori = random.randint(1,10)

            if aleatori < 3:
                valor = random.randint(0.5, 2.0)
            elif aleatori < 7:
                valor = random.randint(2.0,3.5)
            elif aleatori <= 10:
                valor = random.randint(3.5, 5)
        valor = valor * 0.01
        self.poblacio = self.poblacio + self.poblacio*valor

    def actualitzarSenseLlar(self,costHabitabilitatMitja):

        quocient = costHabitabilitatMitja/self.souMitjaTreballador
        quocient = 0.35 - quocient
        percentatge = self.poblacio/self.personesSenseLlar
        percentatge = percentatge * quocient
        self.personesSenseLlar +=  math.ceil(self.poblacio*percentatge)

    def actualitzacioArtificialSenseLlar(self):
        #Els albergs municipals tenen entre 30 i 50 places. Es prendrà 40 com a mitjana per tal dels càlculs.
        # Donat que el govern inverteix 250_000_000 i un alberg municipal té un cost aproximat de 2.5M d'€
        # Es calcula que el nombre de sense sostre que accedeixen al alber és d'uns 4_0000 cada cop.
        
        #Es calcula que només entre el 20% i el 35% de les persones que accedeixen a un alberg poden tornar a 
        #integrar-se en la societat... Aquest món és una merda.
        aleatori = random.random(0.2,0.35)
        aleatori = math.ceil(aleatori * 40_000)

        if self.personesSenseLlar <= aleatori:
            self.personesSenseLlar = math.ceil(random.random(0.01, 0.03) *self.personesSenseLlar)
        else:
            self.personesSenseLlar = self.personesSenseLlar - aleatori

    def retornaDiesVaga(self):

        return math.floor(3**self.malestar)

    def actualitzarSouMitja(self, imp_poblacio):
        self.souMitjaTreballador = self.souMitjaTreballadorBrut * (1-imp_poblacio)

    def cicleEventual(self, imp_poblacio):

        self.actualitzarSouMitja(imp_poblacio)

        self.eventEmigracio()
        self.eventImmigracio()

        self.actualitzarSenseLlar()
        self.actualitzarMalestar()
    



