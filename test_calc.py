import pytest
from calc import calcular_media

# Teste 1: Média normal
def test_deve_calcular_media_com_sucesso():
    notas = [8.0, 7.0, 9.0]
    resultado = calcular_media(notas)
    assert resultado == 8.0

# Teste 2: Erro com nota menor que zero
def test_deve_retornar_erro_se_nota_menor_que_zero():
    notas = [5.0, -1.0, 8.0]
    with pytest.raises(ValueError, match="A nota deve estar entre 0 e 10"):
        calcular_media(notas)

# Teste 3: Erro com nota maior que 10
def test_deve_retornar_erro_se_nota_maior_que_dez():
    notas = [5.0, 11.0, 8.0]
    with pytest.raises(ValueError, match="A nota deve estar entre 0 e 10"):
        calcular_media(notas)