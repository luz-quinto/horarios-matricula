import unittest
from horarios import hay_cruce


class HorariosTest(unittest.TestCase):
    def test_identicos(self):
        self.assertTrue(hay_cruce("08:00", "10:00", "08:00", "10:00"))

    def test_superposicion(self):
        self.assertTrue(hay_cruce("08:00", "10:00", "09:00", "11:00"))

    def test_contiguos(self):
        self.assertFalse(hay_cruce("08:00", "10:00", "10:00", "11:00"))

    def test_contenido(self):
        self.assertTrue(hay_cruce("09:00", "09:15", "08:00", "10:00"))

    def test_invertido(self):
        with self.assertRaises(ValueError):
            hay_cruce("10:00", "08:00", "09:00", "11:00")

    def test_hora_invalida(self):
        with self.assertRaises(ValueError):
            hay_cruce("25:00", "10:00", "09:00", "11:00")

    def test_separados(self):
        self.assertFalse(hay_cruce("08:00", "09:00", "10:00", "11:00"))
