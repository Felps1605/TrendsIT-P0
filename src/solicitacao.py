"""Preparação da solicitação"""

PROMPT = "Resuma o texto: "

def preparar_solicitacao(entrada: str, prompt: str = PROMPT) -> str:
    return f"{prompt} {entrada}"
