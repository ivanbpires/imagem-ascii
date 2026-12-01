# main.py — o programa principal (FASE 5)
# aqui fica a parte que fala com o utilizador: o menu para escolher a imagem

import os
# os é o módulo que permite ver o que está dentro das pastas

from ascii_art import imagem_para_ascii
# aqui importamos a nossa função do ficheiro ascii_art.py (sem o .py)

PASTA_IMAGENS = "imagens"
# o nome da pasta onde estão as imagens

EXTENSOES = (".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp")
# os tipos de ficheiro que contam como imagem


def listar_imagens():
    """Devolve a lista com os nomes das imagens da pasta, por ordem alfabética."""
    imagens = []
    for nome in sorted(os.listdir(PASTA_IMAGENS)):
        # os.listdir dá tudo o que está dentro da pasta, e o sorted põe por ordem
        if nome.lower().endswith(EXTENSOES):
            # .lower() passa para minúsculas, para FOTO.PNG também contar
            # .endswith() vê se o nome acaba numa das extensões
            imagens.append(nome)
    return imagens


def escolher_imagem(imagens):
    """Mostra as imagens numeradas e devolve o nome da escolhida (ou None para sair)."""
    opcoes = {}
    # dicionário número -> nome da imagem, ex.: {"1": "carinha.png"}

    for numero, nome in enumerate(imagens, start=1):
        opcoes[str(numero)] = nome
        print(f"{numero} - {nome}")
    print("0 - Sair")

    while True:
        escolha = input("Número da imagem: ").strip()
        if escolha == "0":
            return None
        if escolha in opcoes:
            return opcoes[escolha]
        print("Opção inválida")


def main():
    while True:
        imagens = listar_imagens()
        # lê a pasta de novo a cada volta, para apanhar imagens novas

        if len(imagens) == 0:
            print("Não há imagens na pasta imagens/.")
            break

        print("\n=== IMAGEM ASCII ===")
        nome = escolher_imagem(imagens)

        if nome is None:
            print("Até à próxima!")
            break

        caminho = os.path.join(PASTA_IMAGENS, nome)
        # os.path.join junta a pasta e o nome do ficheiro: imagens/carinha.png

        print(imagem_para_ascii(caminho))


if __name__ == "__main__":
    main()