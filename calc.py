def calcular_media(notas):
    for nota in notas:
        if nota < 0 or nota > 10:
            raise ValueError("A nota deve estar entre 0 e 10")
    soma = sum(notas)
    quantidade = len(notas)

    return soma / quantidade