class accio():
    """
    Atributs:
        cost: Quant costa aquesta acció.
        nom: Nom de l'accio.
    Mètodes:
        esFactible: Retorna si donat un presupost es pot assumir duur a terme aquesta acció.
    """

    def __init__(self,cost, nom):

        self.cost = cost
        self.nom = nom

    def esFactible(self, presupost):
        return presupost >= self.cost
    
    def retornaNom(self):
        return self.nom
    
    def retornaCost(self):
        return self.cost