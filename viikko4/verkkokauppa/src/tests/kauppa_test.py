import unittest
from unittest.mock import Mock, ANY
from kauppa import Kauppa
from viitegeneraattori import Viitegeneraattori
from varasto import Varasto
from tuote import Tuote

class TestKauppa(unittest.TestCase):
    def setUp(self):
        pankki_mock = Mock()
        viitegeneraattori_mock = Mock()
        viitegeneraattori_mock.uusi.return_value = 42
        varasto_mock = Mock()
        self.varasto_saldot = {1: 10, 2: 5}

        def varasto_saldo(tuote_id):
            return self.varasto_saldot.get(tuote_id)

        def varasto_hae_tuote(tuote_id):
            if tuote_id == 1:
                return Tuote(1, "maito", 5)
            if tuote_id == 2:
                return Tuote(2, "leipä", 3)

        varasto_mock.saldo.side_effect = varasto_saldo
        varasto_mock.hae_tuote.side_effect = varasto_hae_tuote

        self.varasto_mock = varasto_mock
        self.viitegeneraattori_mock = viitegeneraattori_mock
        self.pankki_mock = pankki_mock
        self.kauppa = Kauppa(varasto_mock, pankki_mock, viitegeneraattori_mock)

    def test_maksettaessa_ostos_pankin_metodia_tilisiirto_kutsutaan(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called()

    def test_tehdaan_otos_ja_suoritetaan_maksu(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with("pekka", 42, "12345", ANY, 5)

    def test_tehdaan_ostos_kaksi_eri_tuotetta(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with("pekka", 42, "12345", ANY, 8)

    def test_tehdaan_ostos_kaksi_samaa_tuotetta(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with("pekka", 42, "12345", ANY, 10)

    def test_tehdaan_ostos_yksi_tavallinen_ja_yksi_loppu(self):
        self.varasto_saldot[2] = 0
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        self.pankki_mock.tilisiirto.assert_called_with("pekka", 42, "12345", ANY, 5)

    def test_aloita_asiointi_nollaa_edellisen_ostoksen_tiedot(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("matti", "67890")

        self.pankki_mock.tilisiirto.assert_called_with("matti", 42, "67890", ANY, 3)

    def test_jokaiselle_maksutapahtumalle_uusi_viitenumero(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)
        self.kauppa.tilimaksu("pekka", "12345")

        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("matti", "67890")

        self.assertEqual(self.kauppa._viitegeneraattori.uusi.call_count, 2)

    def test_varastossa_ei_ole_tuotetta_ei_lisata_koriin(self):
        self.varasto_saldot[2] = 0
        self.kauppa.aloita_asiointi()

        self.kauppa.lisaa_koriin(2)
        self.kauppa.tilimaksu("pekka", "12345")

        self.varasto_mock.hae_tuote.assert_not_called()
        self.pankki_mock.tilisiirto.assert_called_with(
            "pekka", 42, "12345", ANY, 0
        )

    def test_korista_poistaminen_palauttaa_tuotteen_varastoon(self):
        self.kauppa.aloita_asiointi()
        self.kauppa.lisaa_koriin(1)

        self.kauppa.poista_korista(1)

        tuote = Tuote(1, "maito", 5)
        self.varasto_mock.palauta_varastoon.assert_called_once_with(tuote)

    def test_tilimaksu_palauttaa_pankin_palauttaman_arvon(self):
        self.pankki_mock.tilisiirto.return_value = True
        self.kauppa.aloita_asiointi()

        tulos = self.kauppa.tilimaksu("pekka", "12345")

        self.assertTrue(tulos)