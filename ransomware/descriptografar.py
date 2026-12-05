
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
# 1. CARREGAR A CHAVE
# ==========================================

def carregar_chave():
    """Carrega a chave utilizada na criptografia."""

    if not ARQUIVO_CHAVE.exists():
        raise FileNotFoundError(
            "Chave não encontrada. Verifique se chave.key existe."
        )

    return ARQUIVO_CHAVE.read_bytes()


# ==========================================
# 2. IDENTIFICAR ARQUIVOS CRIPTOGRAFADOS
# ==========================================

def encontrar_arquivos():
    """
    Localiza somente arquivos .txt.enc diretamente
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
            and arquivo.name.endswith(".txt.enc")
        ):
            arquivos.append(arquivo)

    return sorted(arquivos)


# ==========================================
# 3. DESCRIPTOGRAFAR UM ARQUIVO
# ==========================================

def descriptografar_arquivo(arquivo, ferramenta):
    """
    Descriptografa uma cópia .enc e cria um novo
    arquivo .restaurado.txt.
    O arquivo criptografado permanece intacto.
    """

    nome_original = arquivo.name.removesuffix(".enc")

    destino = arquivo.with_name(
        nome_original + ".restaurado.txt"
    )

    if destino.exists():
        print(
            f"[!] Arquivo restaurado já existe: {destino.name}"
        )
        return False

    dados_criptografados = arquivo.read_bytes()

    dados_restaurados = ferramenta.decrypt(
        dados_criptografados
    )

    with open(destino, "xb") as resultado:
        resultado.write(dados_restaurados)

    print(f"[+] Arquivo restaurado: {destino.name}")

    return True


# ==========================================
# 4. EXECUÇÃO PRINCIPAL
# ==========================================

def main():

    print("=" * 45)
    print(" SIMULADOR EDUCACIONAL - DESCRIPTOGRAFIA")
    print("=" * 45)

    print("\nATENÇÃO:")
    print("Esta simulação atua somente nos arquivos .txt.enc")
    print("da pasta arquivos_teste.")
    print("Os arquivos criptografados não serão modificados.")

    confirmacao = input(
        "\nDigite RESTAURAR para continuar: "
    )

    if confirmacao != "RESTAURAR":
        print("\n[-] Operação cancelada.")
        return

    try:
        arquivos = encontrar_arquivos()

        if not arquivos:
            print("\n[-] Nenhum arquivo criptografado encontrado.")
            return

        print(f"\n[+] Arquivos encontrados: {len(arquivos)}")

        chave = carregar_chave()
        ferramenta = Fernet(chave)

        sucessos = 0
        falhas = 0

        for arquivo in arquivos:

            try:
                if descriptografar_arquivo(arquivo, ferramenta):
                    sucessos += 1

            except InvalidToken:
                falhas += 1
                print(
                    f"[ERRO] Chave inválida ou arquivo adulterado: "
                    f"{arquivo.name}"
                )

            except OSError as erro:
                falhas += 1
                print(f"[ERRO] {arquivo.name}: {erro}")

        print("\n" + "=" * 45)
        print(" RESTAURAÇÃO FINALIZADA")
        print("=" * 45)
        print(f"Arquivos restaurados: {sucessos}")
        print(f"Arquivos com falha: {falhas}")
        print(f"Arquivos criptografados preservados: {len(arquivos)}")

    except (OSError, ValueError) as erro:
        print(f"\n[ERRO] {erro}")


if __name__ == "__main__":
    main()

