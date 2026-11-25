import pytest
import Conversion as con

def test_pulgadas_cm();
    assert con.centimetrosApulgadas(5.08) == 2
    assert con.pulgadasAcentimetros(2) == 5.08

def test_pies_metros():
    assert con.piesAmetros(1) == 0.3048
    assert con.metrosApies(0.3048) == 1

def test_millas_km():
    assert con.millasAkilometros(1) == 1.60934
    assert con.kilometrosAmillas(1.60934) == 1
