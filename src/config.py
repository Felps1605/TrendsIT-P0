"""Carregamento da configuração do ambiente"""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Valores padrão, usados quando a variável não existe no .env
DEFAULT_TIMEOUT_MS = 30_000
DEFAULT_TEMPERATURE = 1.0
DEFAULT_MAX_OUTPUT_TOKENS = 1024
DEFAULT_N_PALAVRAS = 200

DEFAULT_SYSTEM_INSTRUCTION = "Você é um resumidor de texto, sua função é ler o texto, produzir e devolver um resumo em português de aproximadamente {n_palavras} palavras. se o texto não tiver informações o suficiente para resumir, devolva uma mensagem indicando isso. não escreva nada que não seja o resumo ou mensagem de texto curto"

def _ler(nome, default, tipo):
    """Lê uma variável de ambiente; usa o padrão se ausente ou vazia e verifica o tipo"""
    valor = os.getenv(nome)
    if valor is None or valor.strip() == "":
        valor = default
    try: 
        return tipo(valor)
    except ValueError:
        raise ValueError(f"{nome} deve ser um valor do tipo {tipo}")


@dataclass(frozen=True)
class Config:
    api_key: str
    model: str
    timeout_ms: int
    temperature: float
    max_output_tokens: int
    n_palavras: int
    system_instruction: str


def carregar_config() -> Config:
    load_dotenv()

    api_key = os.getenv("GENAI_API_KEY")
    model = os.getenv("GENAI_MODEL")

    timeout_ms = _ler("TIMEOUT_MS", DEFAULT_TIMEOUT_MS, int)
    temperature = _ler("TEMPERATURE", DEFAULT_TEMPERATURE, float)
    max_output_tokens = _ler("MAX_OUTPUT_TOKENS", DEFAULT_MAX_OUTPUT_TOKENS, int)
    n_palavras = _ler("N_PALAVRAS", DEFAULT_N_PALAVRAS, int)
    
    system_instruction = _ler("SYSTEM_INSTRUCTION", DEFAULT_SYSTEM_INSTRUCTION, str)
    system_instruction = system_instruction.replace("{n_palavras}", str(n_palavras))

    if not api_key:
        raise ValueError("Chave de API não especificada")
    if not model:
        raise ValueError("Modelo LLM não especificado")

    if timeout_ms < 10000:
        raise ValueError("Limite de tempo de resposta muito baixo")
    
    if temperature < 0.0 or temperature > 2.0:
        raise ValueError("Valor de Temperatura fora da faixa aceitada (0.0 - 2.0)")

    if max_output_tokens < 1:
        raise ValueError("Valor máximo de tokens da resposta não pode ser menor que 1")

    if n_palavras < 1:
            raise ValueError("Número de palavras da resposta não pode ser um valor menor que 1")

    

    return Config(api_key=api_key,
                    model=model,
                    timeout_ms = timeout_ms,
                    temperature = temperature,
                    max_output_tokens = max_output_tokens,
                    n_palavras = n_palavras,
                    system_instruction = system_instruction
                    )
