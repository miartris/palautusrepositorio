class Sovelluslogiikka:
    def __init__(self, arvo=0, aiemmat_arvot=[]):
        self._arvo = arvo
        self._aiemmat_arvot = aiemmat_arvot

    def miinus(self, operandi):
        self.puske_arvo_aiempiin()
        self._arvo = self._arvo - operandi


    def plus(self, operandi):
        self.puske_arvo_aiempiin()
        self._arvo = self._arvo + operandi

    def nollaa(self):
        self._arvo = 0

    def kumoa(self):
        if len(self._aiemmat_arvot) > 0:
            self._arvo = self._aiemmat_arvot.pop()
        else:
            self._arvo = self._arvo

    def aseta_arvo(self, arvo):
        self._arvo = arvo

    def puske_arvo_aiempiin(self):
        self._aiemmat_arvot.append(self._arvo)

    def arvo(self):
        return self._arvo

    def aiemmat(self):
        return self._aiemmat_arvot
