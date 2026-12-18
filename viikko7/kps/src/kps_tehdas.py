from collections.abc import Callable
from kps import KPS
from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly


class KPSTehdas:
    _PELIT: dict[str, Callable[[], KPS]] = {
        "a": KPSPelaajaVsPelaaja,
        "b": KPSTekoaly,
        "c": KPSParempiTekoaly,
    }

    @staticmethod
    def luo_peli(valinta: str) -> KPS | None:
        luoja = KPSTehdas._PELIT.get(valinta[-1:])
        return luoja() if luoja is not None else None
