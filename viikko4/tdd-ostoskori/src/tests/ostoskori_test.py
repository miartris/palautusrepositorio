import unittest
from ostoskori import Ostoskori
from tuote import Tuote

class TestOstoskori(unittest.TestCase):
    def setUp(self):
        self.kori = Ostoskori()
        self.tuotteet = [Tuote("Maito", 5), Tuote("Kaali", 1)]

    def test_ostoskorin_hinta_ja_tavaroiden_maara_alussa(self):
        self.assertEqual(self.kori.tavaroita_korissa(), 0)
        self.assertEqual(self.kori.hinta(), 0)

    def test_lisays_lisaa_koriin_esineen_hinta_sama_kuin_tuote(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.assertEqual(self.kori.hinta(), 5)
        self.assertEqual(self.kori.hinta(), self.tuotteet[0].hinta())

    def test_kaksi_tuotetta_koko_kaksi_ja_hinta_kahden_tuotteen_hinta(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.kori.lisaa_tuote(self.tuotteet[1])
        self.assertEqual(self.kori.tavaroita_korissa(), 2)
        self.assertEqual(
            self.kori.hinta(),
            self.tuotteet[0].hinta() + self.tuotteet[1].hinta()
        )

    def test_kaksi_samaa_kaksi_tavaraa_korissa(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.assertEqual(self.kori.tavaroita_korissa(), 2)
        self.assertEqual(self.kori.hinta(), self.tuotteet[0].hinta() * 2)

    def test_ostosten_pituus_yksi(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.assertEqual(len(self.kori.ostokset), 1)

    def test_ostos_on_oikea(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.assertEqual(self.kori.ostokset[0].tuotteen_nimi(), self.tuotteet[0].nimi())

    def test_kaksi_erilaista_tuotetta_on_kaksi_ostosta(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.kori.lisaa_tuote(self.tuotteet[1])
        self.assertEqual(len(self.kori.ostokset), 2)

    def test_kaksi_samaa_tuotetta_on_yksi_ostos_lukumaaralla_kaksi(self):
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.kori.lisaa_tuote(self.tuotteet[0])
        self.assertEqual(len(self.kori.ostokset), 1)
        self.assertEqual(self.kori.ostokset[0].lukumaara(), 2)

    