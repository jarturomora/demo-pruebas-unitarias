import pytest
from envio import gastos_envio

# Inician las pruebas

def test_por_debajo_de_50():
    assert gastos_envio(49.99) == 5


def test_en_50():
    assert gastos_envio(50) == 0


def test_por_encima_de_50():
    assert gastos_envio(50.01) == 0


def test_subtotal_invalido():
    with pytest.raises(ValueError):
        gastos_envio(0)
    with pytest.raises(ValueError):
        gastos_envio(-1)
