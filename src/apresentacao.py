"""Apresentação do resultado: tudo o que o usuário vê na tela."""

LINHA = "-" * 16


def exibir_cabecalho() -> None:
    print(LINHA)
    print("RESUMIDOR DE TEXTO")
    print(LINHA)


def exibir_resultado(texto: str) -> None:
    print(LINHA)
    print("RESUMO:")
    print(texto)


def exibir_erro(erro: Exception) -> None:
    print(LINHA)
    print(f"ERRO: {erro}")
