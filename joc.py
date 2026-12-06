from fonsInversio import fons
from govern import govern
from poblacio import poblacio
from estat import estat


class joc():

    """
    Atributs:
        - govern: Actor que pren les decisions.
        - poblacio: Variable d'entorn.
        - fons: Variable d'entorn.
        - any: loop actual.
        - estatActual: Conté l'informació de l'estat actual, el formata i en calcula les recompenses.
        
    Mètodes:
        - retornaEstat: Retorna l'estat actual. S'utilitza per a que l'actor pugui prendre decisions.
        - retornaAccions: Retorna les accions possibles del actor.
        - codificaEstat: Converteix l'estat en un identificador únic per a poder usar-lo com a clau de diccionari. 
        - codificaAccio: Dónada una acció la codifica amb un identificador únic per a poder usar-se com a clau de diccionari.
        - llistaAccionsPossibles: Llista les accions possibles que pot duur a terme el govern.
        - efectuaAccio: Dónada una acció en determina el outcome i n'aplica els canvis.
        - retornaRecompensaActual: Retorna la recompensa de l'estat actual.
        - 

    NOTA: Recordeu que caldrà afegir més coses
    """

    def __init__(self):

        self.any = 0
        self.govern =  govern()
        self.estatActual = estat(1,2,3)
        