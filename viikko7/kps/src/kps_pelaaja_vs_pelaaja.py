from kps import KPS


class KPSPelaajaVsPelaaja(KPS):
    def _hae_tokan_siirto(self) -> str:
        return input("Toisen pelaajan siirto: ")
