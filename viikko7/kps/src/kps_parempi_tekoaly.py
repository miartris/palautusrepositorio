from kps import KPSPelaajaVsTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSPelaajaVsTekoaly):
    def __init__(self) -> None:
        super().__init__(TekoalyParannettu(10))

    def _siirron_jalkeen(self, ekan_siirto: str) -> None:
        self._tekoaly.aseta_siirto(ekan_siirto)
