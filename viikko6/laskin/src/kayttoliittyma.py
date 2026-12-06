from enum import Enum
from tkinter import ttk, constants, StringVar


class Komento(Enum):
    SUMMA = 1
    EROTUS = 2
    NOLLAUS = 3
    KUMOA = 4


class Kayttoliittyma:
    def __init__(self, sovelluslogiikka, root):
        self._sovelluslogiikka = sovelluslogiikka
        self._root = root
        self._historia = []
        self._arvo_var: StringVar
        self._syote_kentta: ttk.Entry
        self._nollaus_painike: ttk.Button
        self._kumoa_painike: ttk.Button

        self._komennot = {
            Komento.SUMMA : Summa(sovelluslogiikka, self._lue_syote),
            Komento.EROTUS : Erotus(sovelluslogiikka, self._lue_syote),
            Komento.NOLLAUS: Nollaus(sovelluslogiikka, self._lue_syote),
            Komento.KUMOA: Kumoa(sovelluslogiikka, self._lue_syote, self._historia)
        }

    def kaynnista(self):
        kehys = ttk.Frame(self._root, padding=10)
        kehys.grid()

        self._arvo_var = StringVar(self._root, value=str(self._sovelluslogiikka.arvo()))
        ttk.Label(kehys, textvariable=self._arvo_var).grid(row=0, column=0, columnspan=2)

        self._syote_kentta = ttk.Entry(kehys)
        self._syote_kentta.grid(row=1, column=0, columnspan=2, sticky="ew")

        ttk.Button(
            kehys,
            text="Summa",
            command=lambda: self._suorita_komento(Komento.SUMMA)
        ).grid(row=2, column=0, sticky="ew")
        ttk.Button(
            kehys,
            text="Erotus",
            command=lambda: self._suorita_komento(Komento.EROTUS)
        ).grid(row=2, column=1, sticky="ew")

        self._nollaus_painike = ttk.Button(
            kehys,
            text="Nollaa",
            command=lambda: self._suorita_komento(Komento.NOLLAUS),
            state=constants.DISABLED
        )
        self._nollaus_painike.grid(row=3, column=0, sticky="ew")

        self._kumoa_painike = ttk.Button(
            kehys,
            text="Kumoa",
            command=lambda: self._suorita_komento(Komento.KUMOA),
            state=constants.DISABLED
        )
        self._kumoa_painike.grid(row=3, column=1, sticky="ew")

        self._syote_kentta.focus()
     
    def _lue_syote(self):
        return self._syote_kentta.get()

    def _suorita_komento(self, komento):
        komento_olio = self._komennot[komento]
        try:
            komento_olio.suorita()
        except ValueError:
            return

        if komento != Komento.KUMOA:
            self._historia.append(komento_olio)

        if self._historia:
            self._kumoa_painike["state"] = constants.NORMAL
        else:
            self._kumoa_painike["state"] = constants.DISABLED

        if self._sovelluslogiikka.arvo() == 0:
            self._nollaus_painike["state"] = constants.DISABLED
        else:
            self._nollaus_painike["state"] = constants.NORMAL

        self._syote_kentta.delete(0, constants.END)
        self._arvo_var.set(self._sovelluslogiikka.arvo())


class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._operandit = []

    def suorita(self):
        operandi = int(self._lue_syote())
        self._sovelluslogiikka.plus(operandi)
        self._operandit.append(operandi)

    def kumoa(self):
        self._sovelluslogiikka.miinus(self._operandit.pop())


class Erotus:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._operandit = []

    def suorita(self):
        operandi = int(self._lue_syote())
        self._sovelluslogiikka.miinus(operandi)
        self._operandit.append(operandi)

    def kumoa(self):
        self._sovelluslogiikka.plus(self._operandit.pop())


class Nollaus:
    def __init__(self, sovelluslogiikka, _lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._arvot = []

    def suorita(self):
        self._arvot.append(self._sovelluslogiikka.arvo())
        self._sovelluslogiikka.nollaa()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._arvot.pop())


class Kumoa:
    def __init__(self, sovelluslogiikka, _lue_syote, historia):
        self._sovelluslogiikka = sovelluslogiikka
        self._historia = historia
        self._arvot = []

    def suorita(self):
        if self._historia:
            self._arvot.append(self._sovelluslogiikka.arvo())
            self._historia.pop().kumoa()

    def kumoa(self):
        if self._arvot:
            self._sovelluslogiikka.aseta_arvo(self._arvot.pop())

