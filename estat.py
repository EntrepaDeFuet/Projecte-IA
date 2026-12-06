class estat():

    """
    estat: Aquesta classe s'inicialitza cada cop utilitzan com a paràmetres dades extretes del entorn, del joc i del govern.
    Qui disposa i calcula d'aquest objecte és el joc. Aquesta classe és invisible per la resta de classes.
    """

    def __init__(self,parametre1,parametre2,parametre3):
        #Atributs i paràmetres d'exemple
        self.atribut1= parametre1
        self.atribut2= parametre2
        self.atribut3 = parametre3
