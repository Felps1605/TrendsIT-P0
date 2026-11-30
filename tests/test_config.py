import pytest
from config import carregar_config


@pytest.fixture(autouse=True)
def ambiente_limpo(monkeypatch):
    monkeypatch.setattr("config.load_dotenv", lambda: None)
    for nome in ("TIMEOUT_MS", "TEMPERATURE", "MAX_OUTPUT_TOKENS", "N_PALAVRAS", "SYSTEM_INSTRUCTION"):
        monkeypatch.delenv(nome, raising=False)
    monkeypatch.setenv("GENAI_API_KEY", "chave-de-teste")
    monkeypatch.setenv("GENAI_MODEL", "modelo-de-teste")


def test_usa_valores_padrao_quando_ausentes():
    config = carregar_config()
    assert config.timeout_ms == 30_000
    assert config.temperature == 1.0


def test_chave_ausente_levanta_erro(monkeypatch):
    monkeypatch.delenv("GENAI_API_KEY")
    with pytest.raises(ValueError, match="Chave de API"):
        carregar_config()


def test_temperatura_zero_e_valida(monkeypatch):
    monkeypatch.setenv("TEMPERATURE", "0")
    assert carregar_config().temperature == 0.0

def test_temperatura_tres_levanta_erro(monkeypatch):
    monkeypatch.setenv("TEMPERATURE", "3.0")
    with pytest.raises(ValueError, match="Temperatura"):
        carregar_config()

def test_system_instruction_default(monkeypatch):
    monkeypatch.setenv("N_PALAVRAS", "300")
    assert carregar_config().system_instruction == "Você é um resumidor de texto, sua função é ler o texto, produzir e devolver um resumo em português de aproximadamente 300 palavras. se o texto não tiver informações o suficiente para resumir, devolva uma mensagem indicando isso. não escreva nada que não seja o resumo ou mensagem de texto curto"

def test_timeout_vazio(monkeypatch):
    monkeypatch.setenv("TIMEOUT_MS", "")
    assert carregar_config().timeout_ms == 30000

def test_timeout_muito_baixo_levanta_erro(monkeypatch):
    monkeypatch.setenv("TIMEOUT_MS", "9000")
    with pytest.raises(ValueError, match = "tempo"):
        carregar_config()