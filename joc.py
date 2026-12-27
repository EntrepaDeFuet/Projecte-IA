from govern import govern
from mercat import mercat


class joc():

    """
    Atributs:
        - govern: Actor que pren les decisions.
        - any: loop actual.
        - mercat: Mercat conté els actors que conformen l'entorn al que s'enfronta l'actor.
        
    Mètodes:
        - retornaEstat: Retorna l'estat actual. S'utilitza per a que l'actor pugui prendre decisions.
        - retornaAccions: Retorna les accions possibles del actor.
        - llistaAccionsPossibles: Llista les accions possibles que pot duur a terme el govern.
        - efectuaAccio: Dónada una acció en determina el outcome i n'aplica els canvis.
        - retornaRecompensaActual: Retorna la recompensa de l'estat actual.
        - 

    NOTA: Recordeu que caldrà afegir més coses
    """

    def __init__(self):

        self.any = 0
        self.govern =  govern()
        self.mercat = mercat()

    def retornaEstat(self):
        return (self.govern.retornaAccions(), self.mercat.retornaEstatMercat())
    
    def retornaAccions(self):
        return self.govern.retornaAccions()

    def efectuaAccio(self, nom_accio):

        recapte = self.mercat.produirAccio(nom_accio)
        self.govern.accioFeta(nom_accio)

        self.govern.aprovarPresupostos(recapte)

        return self.retornaEstat()

    def retornaRecompensaActual(self):

        return self.mercat.retornaRecompensa()