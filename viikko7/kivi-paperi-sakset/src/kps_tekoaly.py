from kps_peli import KPSPeliTekoaly
from tekoaly import Tekoaly


class KPSTekoaly(KPSPeliTekoaly):
    def __init__(self):
        super().__init__(Tekoaly())
