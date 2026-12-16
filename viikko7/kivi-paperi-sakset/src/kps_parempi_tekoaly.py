from kps_peli import KPSPeliTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSPeliTekoaly):
    def __init__(self):
        super().__init__(TekoalyParannettu(10))
