from apresentacao import exibir_cabecalho, exibir_erro, exibir_resultado
from client import chamar_modelo, criar_cliente
from config import carregar_config
from entrada import capturar_entrada
from resposta import extrair_texto
from solicitacao import preparar_solicitacao


def main() -> None:
    exibir_cabecalho()
    try:
        config = carregar_config()
        client = criar_cliente(config)

        entrada = capturar_entrada()
        conteudo = preparar_solicitacao(entrada)
        resposta = chamar_modelo(client, config, conteudo)
        texto = extrair_texto(resposta)
    except (ValueError, TimeoutError, RuntimeError) as e:
        exibir_erro(e)
        return

    exibir_resultado(texto)


if __name__ == "__main__":
    main()
