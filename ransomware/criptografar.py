
from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path
import os

# ==========================================
# CONFIGURAÇÕES DO LABORATÓRIO
# ==========================================

DIRETORIO_BASE = Path(__file__).resolve().parent
DIRETORIO_TESTE = DIRETORIO_BASE / "arquivos_teste"
ARQUIVO_CHAVE = DIRETORIO_BASE / "chave.key"

# ==========================================
# 1. GERAR E SALVAR A CHAVE
# ==========================================

def gerar_chave():
    """Gera uma chave Fernet e salva no laboratório."""

    if ARQUIVO_CHAVE.exists():
        raise FileExistsError(
            "A chave já existe! Não será substituída."
        )

    chave = Fernet.generate_key()

    with open(ARQUIVO_CHAVE, "xb") as arquivo:
        arquivo.write(chave)

    # Restringe as permissões da chave no Linux.
    os.chmod(ARQUIVO_CHAVE, 0o600)

    print("[+] Chave de criptografia gerada.")


# ==========================================
# 2. CARREGAR A CHAVE
# ==========================================

def carregar_chave():
    """Carrega a chave utilizada na criptografia."""

    if not ARQUIVO_CHAVE.exists():
        raise FileNotFoundError(
            "Chave não encontrada. Gere a chave primeiro."
        )

    return ARQUIVO_CHAVE.read_bytes()


# ==========================================
# 3. IDENTIFICAR ARQUIVOS DE TESTE
# ==========================================

def encontrar_arquivos():
    """
    Localiza somente arquivos .txt diretamente
    dentro da pasta arquivos_teste.
    Não percorre outras pastas.
    """

    if not DIRETORIO_TESTE.is_dir():
        raise FileNotFoundError(
            f"Pasta de testes não encontrada: {DIRETORIO_TESTE}"
        )

    arquivos = []

    for arquivo in DIRETORIO_TESTE.iterdir():

        if (
            arquivo.is_file()
            and not arquivo.is_symlink()
            and arquivo.suffix.lower() == ".txt"
            and not arquivo.name.endswith(".restaurado.txt")
        ):
            arquivos.append(arquivo)

    return sorted(arquivos)


# ==========================================
# 4. CRIPTOGRAFAR UM ARQUIVO
# ==========================================

def criptografar_arquivo(arquivo, ferramenta):
    """
    Cria uma cópia criptografada com extensão .enc.
    O arquivo original permanece intacto.
    """

    destino = arquivo.with_name(arquivo.name + ".enc")

    if destino.exists():
        print(f"[!] Cópia criptografada já existe: {destino.name}")
        return False

    dados = arquivo.read_bytes()

    dados_criptografados = ferramenta.encrypt(dados)

    with open(destino, "xb") as resultado:
        resultado.write(dados_criptografados)

    print(f"[+] Arquivo criptografado: {destino.name}")

    return True


# ==========================================
# 5. EXECUÇÃO PRINCIPAL
# ==========================================

def main():

    print("=" * 45)
    print(" SIMULADOR EDUCACIONAL DE RANSOMWARE")
    print("=" * 45)

    print("\nATENÇÃO:")
    print("Esta simulação atua somente em arquivos .txt")
    print("da pasta arquivos_teste.")
    print("Os arquivos originais não serão modificados.")

    confirmacao = input(
        "\nDigite SIMULAR para continuar: "
    )

    if confirmacao != "SIMULAR":
        print("\n[-] Operação cancelada.")
        return

    try:
        arquivos = encontrar_arquivos()

        if not arquivos:
            print("\n[-] Nenhum arquivo de teste encontrado.")
            return

        print(f"\n[+] Arquivos encontrados: {len(arquivos)}")

        gerar_chave()
        chave = carregar_chave()

        ferramenta = Fernet(chave)

        sucessos = 0

        for arquivo in arquivos:
            if criptografar_arquivo(arquivo, ferramenta):
                sucessos += 1

        print("\n" + "=" * 45)
        print(" SIMULAÇÃO FINALIZADA")
        print("=" * 45)
        print(f"Arquivos criptografados: {sucessos}")
        print(f"Arquivos originais preservados: {len(arquivos)}")
        print(f"Chave salva em: {ARQUIVO_CHAVE.name}")

    except (OSError, ValueError, InvalidToken) as erro:
        print(f"\n[ERRO] {erro}")


if __name__ == "__main__":
    main()

