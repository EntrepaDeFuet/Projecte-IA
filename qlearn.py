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

        self.joc = joc