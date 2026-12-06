
class govern():

    """
    Atributs:
        - arques: Diners totals dels que disposa l'estat.
        - creixement: Percentatge d'obtenció de diners que obtè l'estat en funció dels diners que ja té.

    Mètodes:
        - incorporarEstat: donat un estat com a paràmetre el govern l'assumeix com a atribut.
        - retornaAccions: Retorna les accions possibles donat l'estat del govern i a partir de l'informació que obtè de l'estat.

    
    """

    def __init__(self):

        self.arques = 1000000000
        self.creixement = 0.08

