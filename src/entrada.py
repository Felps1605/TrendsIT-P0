"""Captura de Entrada do usuário"""


def capturar_entrada(mensagem: str = "Insira sua entrada: ") -> str:
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Entrada vazia, insira novamente.")
