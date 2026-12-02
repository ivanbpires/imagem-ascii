# main.py — o programa principal (FASE 7)
# aqui fica a parte que fala com o utilizador: o menu, as perguntas e as mensagens de erro

import os
# os é o módulo que permite ver o que está dentro das pastas

from PIL import UnidentifiedImageError
# o erro que a Pillow levanta quando um ficheiro não é uma imagem válida

from ascii_art import desenho_para_codigo, guardar_texto, imagem_para_ascii
# aqui importamos as nossas funções do ficheiro ascii_art.py (sem o .py)

PASTA_IMAGENS = "imagens"
PASTA_SAIDAS = "saidas"
# a pasta onde ficam os desenhos guardados (o .gitignore deixa-a de fora do repositório)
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


def perguntar_guardar(nome, desenho):
    """Pergunta se e como guardar o desenho, e guarda-o na pasta saidas/.

    Devolve True se o utilizador escolheu sair do programa (opção 0).
    """
    print("Guardar o desenho?")
    print("1 - Num ficheiro .txt")
    print("2 - Num ficheiro .py (com os print prontos a colar)")
    print("3 - Os dois")
    print("0 - Não, sair do programa")
    escolha = input("Opção (Enter = não guardar e voltar ao menu): ").strip()

    if escolha == "0":
        return True
        # a opção 0 avisa a main() de que é para sair

    if escolha not in ("1", "2", "3"):
        return False
        # Enter ou outra resposta: não guarda nada e volta ao menu

    os.makedirs(PASTA_SAIDAS, exist_ok=True)
    # cria a pasta saidas/ (o exist_ok=True evita o erro se ela já existir)

    nome_base = os.path.splitext(nome)[0]
    # .splitext separa o nome da extensão: "carinha.png" -> ("carinha", ".png") -> fica "carinha"

    if escolha in ("1", "3"):
        caminho = os.path.join(PASTA_SAIDAS, nome_base + ".txt")
        guardar_texto(desenho, caminho)
        print(f"Guardado em {caminho}")

    if escolha in ("2", "3"):
        caminho = os.path.join(PASTA_SAIDAS, nome_base + ".py")
        guardar_texto(desenho_para_codigo(desenho), caminho)
        print(f"Guardado em {caminho}")

    return False
    # guardou o que pediu e volta ao menu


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
            sair = perguntar_guardar(nome, desenho)
            if sair:
                print("Até à próxima!")
                break
                # a opção 0 termina o programa


if __name__ == "__main__":
    main()