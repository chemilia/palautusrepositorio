from kps_peli import KPSPeli


class KPSPelaajaVsPelaaja(KPSPeli):
    def _anna_tokan_siirto(self):
        return input("Toisen pelaajan siirto: ")
