def calcular_media(lista):
    if not lista:
        return 0

    soma = 0
    for numero in lista:
        soma = soma + numero

    media = soma / len(lista)
    return media

