"""Preparação da solicitação"""

PROMPT = "Produza um resumo do texto que será colado depois dos dois pontos. Se não houver informações o suficiente no texto para fazer um resumo, simplesmente diga isso. Não escreva nenhuma palavra além do resumo ou aviso de texto curto: "


def preparar_solicitacao(entrada: str, prompt: str = PROMPT) -> str:
    return f"{prompt} {entrada}"
