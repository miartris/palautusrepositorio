from kps import KPSPelaajaVsTekoaly
from tekoaly import Tekoaly


class KPSTekoaly(KPSPelaajaVsTekoaly):
    def __init__(self) -> None:
        super().__init__(Tekoaly())
