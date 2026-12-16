from abc import ABC, abstractmethod

from tuomari import Tuomari


class KPSPeli(ABC):
    def pelaa(self):
        tuomari = Tuomari()
        while True:
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            if not self._onko_ok_siirto(ekan_siirto):
                break

            try:
                self.pelaa_kierros(ekan_siirto, tuomari)
            except ValueError:
                break
            print(tuomari)
            if tuomari.onko_ottelu_ohi():
                break

        print("Kiitos!")
        print(tuomari)
        if tuomari.onko_ottelu_ohi():
            voittaja = tuomari.ottelun_voittaja()
            if voittaja == "draw":
                print("Ottelu päättyi tasapeliin.")
            else:
                print(self._ottelun_voittoilmoitus(voittaja))

    def pelaa_kierros(self, ekan_siirto, tuomari, tokan_siirto=None):
        if tuomari.onko_ottelu_ohi():
            raise ValueError("Ottelu on jo päättynyt")
        if not self._onko_ok_siirto(ekan_siirto):
            raise ValueError("Virheellinen ensimmäisen pelaajan siirto")

        if tokan_siirto is None:
            tokan_siirto = self._anna_tokan_siirto()
        if not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Virheellinen toisen pelaajan siirto")

        tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self._siirron_jalkeen(ekan_siirto)
        return tokan_siirto

    @abstractmethod
    def _anna_tokan_siirto(self):
        raise NotImplementedError

    def _siirron_jalkeen(self, ekan_siirto):
        pass

    def _ottelun_voittoilmoitus(self, voittaja):
        voittaja = "Ensimmäinen pelaaja" if voittaja == "first" else "Toinen pelaaja"
        return f"{voittaja} voitti ottelun!"

    @staticmethod
    def _onko_ok_siirto(siirto):
        return siirto in ("k", "p", "s")


class KPSPeliTekoaly(KPSPeli):
    def __init__(self, tekoaly):
        self._tekoaly = tekoaly

    def _anna_tokan_siirto(self):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto

    def _siirron_jalkeen(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)

    def _ottelun_voittoilmoitus(self, voittaja):
        if voittaja == "first":
            return "Sinä voitit ottelun!"
        return "Tietokone voitti ottelun!"