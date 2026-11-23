from ostos import Ostos
from tuote import Tuote

class Ostokset(list):
    def __call__(self):
        return self

class Ostoskori:
    def __init__(self):
        self._ostokset = Ostokset()

    def tavaroita_korissa(self):
        return sum(ostos.lukumaara() for ostos in self._ostokset)

    def hinta(self):
        return sum(ostos.hinta() for ostos in self._ostokset)

    def lisaa_tuote(self, lisattava: Tuote):
        ostos = self._etsi_tuote(lisattava)
        if ostos is not None:
            ostos.muuta_lukumaaraa(1)
        else:
            self._ostokset.append(Ostos(lisattava))

    def poista_tuote(self, poistettava: Tuote):
        ostos = self._etsi_tuote(poistettava)
        if ostos is None:
            return

        ostos.muuta_lukumaaraa(-1)
        if ostos.lukumaara() == 0:
            self._ostokset.remove(ostos)

    def tyhjenna(self):
        self._ostokset.clear()

    @property
    def ostokset(self):
        return self._ostokset

    def _etsi_tuote(self, tuote: Tuote):
        for ostos in self._ostokset:
            if ostos.tuote.nimi() == tuote.nimi():
                return ostos
        return None
