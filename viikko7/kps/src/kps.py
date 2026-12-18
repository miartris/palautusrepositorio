from abc import ABC, abstractmethod
from typing import Protocol

from tuomari import Tuomari


class TekoalyRajapinta(Protocol):
    def anna_siirto(self) -> str:
        ...

    def aseta_siirto(self, siirto: str) -> None:
        ...


class KPS(ABC):
    def pelaa(self) -> None:
        tuomari = Tuomari()

        ekan_siirto = self._hae_ekan_siirto()
        tokan_siirto = self._hae_tokan_siirto()
        self._ilmoita_tokan_siirto(tokan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = self._hae_ekan_siirto()
            tokan_siirto = self._hae_tokan_siirto()
            self._ilmoita_tokan_siirto(tokan_siirto)
            self._siirron_jalkeen(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _hae_ekan_siirto(self) -> str:
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _hae_tokan_siirto(self) -> str:
        ...

    def _ilmoita_tokan_siirto(self, siirto: str) -> None:
        pass

    def _siirron_jalkeen(self, ekan_siirto: str) -> None:
        pass

    @staticmethod
    def _onko_ok_siirto(siirto: str) -> bool:
        return siirto in ("k", "p", "s")


class KPSPelaajaVsTekoaly(KPS):
    def __init__(self, tekoaly: TekoalyRajapinta) -> None:
        self._tekoaly = tekoaly

    def _hae_tokan_siirto(self) -> str:
        return self._tekoaly.anna_siirto()

    def _ilmoita_tokan_siirto(self, siirto: str) -> None:
        print(f"Tietokone valitsi: {siirto}")
