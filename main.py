# main.py — o programa principal (FASE 6)
# aqui fica a parte que fala com o utilizador: o menu, as perguntas e as mensagens de erro

import os
# os é o módulo que permite ver o que está dentro das pastas

from PIL import UnidentifiedImageError
# o erro que a Pillow levanta quando um ficheiro não é uma imagem válida

from ascii_art import imagem_para_ascii
# aqui importamos a nossa função do ficheiro ascii_art.py (sem o .py)

PASTA_IMAGENS = "imagens"
EXTENSOES = (".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp")
LARGURA_PADRAO = 80


def listar_imagens():
    """Devolve a lista com os nomes das imagens da pasta, por ordem alfabética."""
    imagens = []
    for nome in sorted(os.listdir(PASTA_IMAGENS)):
        if nome.lower().endswith(EXTENSOES):
            imagens.append(nome)
    return imagens


def escolher_imagem(imagens):
    """Mostra as imagens numeradas e devolve o nome da escolhida (ou None para sair)."""
    opcoes = {}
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


def pedir_largura():
    """Pede a largura até ser válida (10 a 300). Enter = largura padrão."""
    while True:
        texto = input(f"Largura (10 a 300, Enter = {LARGURA_PADRAO}): ").strip()
        if texto == "":
            return LARGURA_PADRAO
            # Enter sem nada -> usa a largura padrão
        try:
            largura = int(texto)
        except ValueError:
            print("Escreve um número inteiro (ex.: 80).")
            continue
            # continue salta para a volta seguinte do while (pergunta outra vez)
        if 10 <= largura <= 300:
            return largura
        print("A largura tem de estar entre 10 e 300.")


def pedir_inverter():
    """Pergunta se o terminal tem fundo claro. Devolve True ou False."""
    resposta = input("O teu terminal tem fundo claro? (s/n): ").strip().lower()
    return resposta == "s"
    # a comparação já dá True ou False (como no verificar_idade do Exercício 35)


def main():
    while True:
        imagens = listar_imagens()

        if len(imagens) == 0:
            print("Não há imagens na pasta imagens/.")
            break

        print("\n=== IMAGEM ASCII ===")
        nome = escolher_imagem(imagens)

        if nome is None:
            print("Até à próxima!")
            break

        largura = pedir_largura()
        inverter = pedir_inverter()
        caminho = os.path.join(PASTA_IMAGENS, nome)

        try:
            desenho = imagem_para_ascii(caminho, largura, inverter)
        except FileNotFoundError:
            print(f"A imagem '{nome}' já não está na pasta.")
        except UnidentifiedImageError:
            print(f"O ficheiro '{nome}' não é uma imagem válida.")
        else:
            print(desenho)
            # o else só corre se não houve erro no try


if __name__ == "__main__":
    main()