
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTOIHIN = 3

    SAKSIEN_KAYTTOKERRAT = 10

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self.ekan_saksien_kerrat = 0
        self.tokan_saksien_kerrat = 0

    def onko_ottelu_ohi(self):
        return self.ottelun_voittaja() is not None

    def ottelun_voittaja(self):
        eka_voittaa = (
            (self.ekan_pisteet >= self.VOITTOIHIN and self.ekan_pisteet >= self.tokan_pisteet + 2)
            or self.ekan_saksien_kerrat >= self.SAKSIEN_KAYTTOKERRAT
        )
        toka_voittaa = (
            (self.tokan_pisteet >= self.VOITTOIHIN and self.tokan_pisteet >= self.ekan_pisteet + 2)
            or self.tokan_saksien_kerrat >= self.SAKSIEN_KAYTTOKERRAT
        )

        if eka_voittaa and toka_voittaa:
            return "draw"
        if eka_voittaa:
            return "first"
        if toka_voittaa:
            return "second"
        return None

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if ekan_siirto == "s":
            self.ekan_saksien_kerrat += 1
        if tokan_siirto == "s":
            self.tokan_saksien_kerrat += 1

        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
