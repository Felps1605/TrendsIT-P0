import pytest
from config import carregar_config


@pytest.fixture(autouse=True)
def ambiente_limpo(monkeypatch):
    monkeypatch.setattr("config.load_dotenv", lambda: None)
    for nome in ("TIMEOUT_MS", "TEMPERATURE", "MAX_OUTPUT_TOKENS", "N_PALAVRAS"):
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

def test_temperatura_tres_e_invalida(monkeypatch):
    monkeypatch.setenv("TEMPERATURE", "3.0")
    with pytest.raises(ValueError, match="Temperatura"):
        carregar_config()