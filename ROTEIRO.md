# 🗺️ Roteiro do projeto `imagem-ascii`

Este ficheiro é o **diário de bordo** do projeto: mostra como ele foi construído, fase a fase, enquanto aprendia **Python** e **Git**.

**Estado:** ✅ concluído (versão `v1.0`).

**Repositórios:** [GitHub](https://github.com/ivanbpires/imagem-ascii) · [GitLab](https://gitlab.com/ivanbpires/imagem-ascii)

Cada fase termina com um commit e uma tag (`fase-01`, `fase-02`, ...). Para ver o código exatamente como estava numa fase, abre a tag no GitHub/GitLab ou corre `git checkout fase-03`.

## Visão geral

**Tipo:** ⭐ essencial · 🔸 útil · ⚪ opcional (bónus). **Estado:** ✅ feita · ⬜ por fazer.

| Fase | Python | Git | Tipo | Estado |
|---|---|---|---|---|
| 0 | — | Contas, `git config`, repositórios vazios no GitHub e no GitLab | ⭐ | ✅ |
| 1 | Estrutura do projeto e README inicial | `init`, `add`, `commit`, primeiro `push` para os dois | ⭐ | ✅ |
| 2 | O conversor a funcionar (imagem fixa) | `status` e `diff` | ⭐ | ✅ |
| 3 | Função que devolve o texto | Mensagens de commit e `log` | ⭐ | ✅ |
| 4 | Largura e proporção como parâmetros | `restore` (desfazer antes do commit) | ⭐ | ✅ |
| 5 | Biblioteca (`ascii_art.py`) + `main.py` com menu | `git mv`, branches e `merge` | ⭐ | ✅ |
| 6 | Tratamento de erros + inverter o brilho e escolher os caracteres | Branch + merge, versão `v0.1` | ⭐ | ✅ |
| 7 | Guardar em `.txt` + gerar `print(r"...")` prontos a colar | Ignorar ficheiros gerados, issues | 🔸 | ✅ |
| 8 | README final, `requirements.txt`, licença | `pull`, `revert`, release `v1.0` | ⭐ | ✅ |
| Bónus | Versão colorida (ANSI) | — | ⚪ | ⬜ |

---

## Fase 0 — Preparação

**Objetivo:** deixar o computador e as contas prontos, antes de escrever código.

**O que se aprendeu:**
- A diferença entre **Git** (o programa que guarda o histórico, no computador) e **GitHub/GitLab** (sites que guardam os repositórios na internet).
- Configurar o nome e o e-mail que aparecem em cada commit.
- Criar repositórios vazios nos dois sites.

**Onde correr estes comandos:** em qualquer pasta. O `--global` grava a configuração no computador, não num projeto.

**Onde fica o projeto:** numa pasta própria, `C:\projetos_python\imagem-ascii`, aberta sozinha no VS Code (*File → Open Folder*). O `git init` (fase 1) corre **dentro** dessa pasta, nunca em `C:\projetos_python`.

**Comandos Git:**
```bash
git --version
git config --global user.name "O Teu Nome"
git config --global user.email "o-teu-email"
git config --global init.defaultBranch main
git config --global --list
```

---

## Fase 1 — Estrutura inicial e primeiro envio

**Objetivo:** criar a pasta do projeto, os primeiros ficheiros e enviá-los para o GitHub e o GitLab.

**O que se aprendeu:**
- Um repositório é uma pasta vigiada pelo Git; o `git init` cria-a (pasta escondida `.git`).
- O caminho de um ficheiro no Git: **pasta → staging (`add`) → histórico (`commit`) → internet (`push`)**.
- Um projeto pode ter **vários remotes**: aqui, `origin` (GitHub) e `gitlab` (GitLab).
- O `.gitignore` diz ao Git o que nunca deve guardar.

**Comandos Git:**
```bash
git init
git status
git add .
git commit -m "Fase 1: estrutura inicial do projeto"
git remote add origin https://github.com/ivanbpires/imagem-ascii.git
git remote add gitlab https://gitlab.com/ivanbpires/imagem-ascii.git
git remote -v
git push -u origin main
git push -u gitlab main
git tag fase-01
git push origin fase-01
git push gitlab fase-01
```

---

## Fase 2 — O conversor a funcionar

**Objetivo:** a primeira versão do código: abrir uma imagem fixa (`imagens/carinha.png`) e mostrá-la em caracteres.

**O que se aprendeu (Python):**
- Instalar uma biblioteca externa com `pip` (a Pillow) e importá-la (`from PIL import Image`).
- `convert("L")`: tons de cinza, cada pixel passa a ser um brilho de 0 a 255.
- `resize((80, 44))`: cada pixel vira um caractere.
- Dois `for` encaixados: linhas (`y`) e colunas (`x`).
- `brilho * len(caracteres) // 256`: transformar 0-255 numa posição da lista.

**O que se aprendeu (Git):**
- `git status` mostra ficheiros **novos** (untracked) e **modificados** (modified).
- `git diff` mostra **o que mudou** dentro dos ficheiros já guardados: a verde (`+`) o que entrou, a vermelho (`-`) o que saiu. Sai-se com `q`.
- O `git diff` não mostra ficheiros novos: esses só aparecem no `git status`.

**Comandos Git:**
```bash
git status
git diff
git add .
git commit -m "Fase 2: conversor de imagem em ASCII a funcionar"
git push origin
git push gitlab
git tag fase-02
git push origin fase-02
git push gitlab fase-02
```

---

## Fase 3 — A conversão passa a ser uma função

**Objetivo:** pôr a conversão dentro de uma função, `imagem_para_ascii(caminho)`, que **devolve** o desenho em vez de o mostrar. É o primeiro passo para o projeto poder ser usado por outros programas.

**O que se aprendeu (Python):**
- `def` + `return`: a função calcula e **devolve**; quem a chama decide o que fazer com o resultado (mostrar, guardar num ficheiro, enviar...).
- Juntar texto num acumulador: `texto += linha + "\n"` (o `\n` é a quebra de linha).
- Docstring: a frase entre `"""` que diz o que a função faz.

**O que se aprendeu (Git):**
- Boas mensagens de commit: curtas, no imperativo, a dizer **o que** a versão faz.
- `git log`: o histórico completo (autor, data, mensagem). `git log --oneline`: uma linha por commit. Sai-se com `q`.

**Comandos Git:**
```bash
git status
git diff
git add .
git commit -m "Fase 3: transforma a conversão numa função"
git log
git log --oneline
git push origin
git push gitlab
git tag fase-03
git push origin fase-03
git push gitlab fase-03
```

---

## Fase 4 — Largura como parâmetro e proporção automática

**Objetivo:** quem chama a função escolhe a largura do desenho; a altura é calculada sozinha, para qualquer imagem manter a forma.

**O que se aprendeu (Python):**
- Parâmetro com **valor por omissão**: `def imagem_para_ascii(caminho, largura=80)`.
- `foto.width` e `foto.height`: o tamanho da imagem em pixels.
- Proporção: `altura = int(largura * (altura_da_imagem / largura_da_imagem) * 0.5)`. O `0.5` compensa os caracteres serem mais altos do que largos.
- Uma pequena proteção com `if`, para a altura nunca ser 0.

**O que se aprendeu (Git):**
- `git restore <ficheiro>`: **deita fora** as alterações ainda não guardadas e volta à versão do último commit. Não tem volta atrás.
- `git restore --staged <ficheiro>`: tira o ficheiro do staging (desfaz o `git add`), sem perder as alterações.

**Comandos Git:**
```bash
git status
git diff
git restore --staged README.md
git restore README.md
git add .
git commit -m "Fase 4: largura como parâmetro e altura proporcional"
git push origin
git push gitlab
git tag fase-04
git push origin fase-04
git push gitlab fase-04
```

---

## Fase 5 — Biblioteca e menu

**Objetivo:** dar ao projeto a estrutura de uma biblioteca. A função fica no seu próprio módulo (`ascii_art.py`), que qualquer programa pode importar, e o `main.py` tem o menu para escolher a imagem pelo número.

```
imagem-ascii/
├── ascii_art.py   → a função imagem_para_ascii (a "biblioteca")
├── main.py        → o programa: lista as imagens e deixa escolher
└── imagens/
```

**O que se aprendeu (Python):**
- Separar a lógica (`ascii_art.py`) do programa que fala com o utilizador (`main.py`).
- `from ascii_art import imagem_para_ascii`: importar uma função do próprio projeto.
- `if __name__ == "__main__":` para testes rápidos que só correm quando o ficheiro é executado diretamente.
- `os.listdir()`, `.endswith()` e `os.path.join()` para trabalhar com a pasta das imagens.
- O menu numerado com um dicionário e `enumerate()` (o padrão do Lib-Tech).

**O que se aprendeu (Git):**
- **Branches (ramos):** trabalhar numa cópia paralela (`biblioteca-menu`) sem mexer no `main`.
- `git switch`: mudar de ramo (os ficheiros da pasta mudam com ele!).
- `git mv`: mudar o nome de um ficheiro, que o Git mostra como `renamed`.
- `git merge`: juntar o ramo ao `main` (aqui, um *fast-forward*).
- `git branch -d`: apagar um ramo já juntado.
- A pasta `__pycache__/`, criada ao importar o módulo, fica de fora graças ao `.gitignore`.

**Comandos Git:**
```bash
git switch -c biblioteca-menu
git branch
git mv conversor.py ascii_art.py
git add .
git commit -m "Separa a função no módulo ascii_art.py"
git add .
git commit -m "Cria o main.py com o menu para escolher a imagem"
git switch main
git merge biblioteca-menu
git branch -d biblioteca-menu
git push origin
git push gitlab
git tag fase-05
git push origin fase-05
git push gitlab fase-05
```

---

## Fase 6 — Erros e opções

**Objetivo:** o programa deixa de fechar com erro quando algo corre mal, e o desenho ganha opções (largura escolhida pelo utilizador e modo para terminais de fundo claro).

**O que se aprendeu (Python):**
- `raise ValueError(...)` dentro da biblioteca: a função **recusa** valores sem sentido (largura menor que 1, menos de 2 caracteres).
- `try / except / else` no `main.py`: `FileNotFoundError` (a imagem desapareceu) e `UnidentifiedImageError` (o ficheiro não é uma imagem válida).
- A biblioteca **levanta** os erros; o programa que fala com o utilizador é que os **trata** e mostra uma mensagem.
- `continue` dentro de um `while`, para voltar a perguntar.
- Parâmetros novos com valor por omissão: `inverter=False` e `caracteres=CARACTERES_PADRAO`.
- `[::-1]` para inverter a ordem dos caracteres.

**O que se aprendeu (Git):**
- Outro ciclo de **branch → commits → merge** (`erros-opcoes`).
- **Tag anotada** (`git tag -a`), com descrição: a primeira versão "oficial", `v0.1`.
- `git show v0.1`: ver os detalhes de uma tag.

**Comandos Git:**
```bash
git switch -c erros-opcoes
git add .
git commit -m "Trata imagens inválidas e larguras erradas"
git add .
git commit -m "Acrescenta as opções de largura e de fundo claro"
git switch main
git merge erros-opcoes
git branch -d erros-opcoes
git push origin
git push gitlab
git tag fase-06
git push origin fase-06
git push gitlab fase-06
git tag -a v0.1 -m "Primeira versão utilizável"
git show v0.1
git push origin v0.1
git push gitlab v0.1
```

---

## Fase 7 — Levar o desenho para fora do terminal

**Objetivo:** depois de ver o desenho, o utilizador pode guardá-lo num `.txt` e/ou gerar um ficheiro `.py` com uma linha `print(r"...")` por cada linha do desenho, pronto a colar noutro código.

**O que se aprendeu (Python):**
- Escrever ficheiros: `with open(caminho, "w", encoding="utf-8") as ficheiro:` e `ficheiro.write(texto)`.
- Porque é preciso o `encoding="utf-8"`: sem ele, o Windows não consegue guardar caracteres como `░▒▓█`.
- `os.makedirs(pasta, exist_ok=True)` para criar a pasta `saidas/`.
- `os.path.splitext()` para separar o nome da extensão.
- `.splitlines()` para partir um texto nas quebras de linha.
- Gerar código Python a partir de texto, com o caso especial das linhas com aspas ou que terminam com `\`.

**O que se aprendeu (Git):**
- **Issues:** registar uma tarefa no GitHub (issue `#1`) e fechá-la automaticamente com `Closes #1` na mensagem do commit.
- Ignorar os ficheiros **gerados** pelo programa (`saidas/`) e confirmar com `git check-ignore -v`.

**Comandos Git:**
```bash
git switch -c guardar-desenho
git add .
git commit -m "Acrescenta guardar_texto e desenho_para_codigo à biblioteca"
git add .
git commit -m "Pergunta se e como guardar o desenho (Closes #1)"
git check-ignore -v saidas/carinha.txt
git switch main
git merge guardar-desenho
git branch -d guardar-desenho
git push origin
git push gitlab
git tag fase-07
git push origin fase-07
git push gitlab fase-07
```

---

## Fase 8 — Publicação final

**Objetivo:** deixar o projeto pronto e com aspeto profissional para outras pessoas usarem, e publicar a versão `v1.0`.

**O que se aprendeu (Python):**
- `requirements.txt`: a lista das bibliotecas de que o projeto precisa, instaladas de uma vez com `pip install -r requirements.txt`.
- Um README completo: o que faz, instalação, como usar, como usar como biblioteca, estrutura e créditos.

**O que se aprendeu (Git):**
- Criar um ficheiro (a licença MIT) **no site** e trazê-lo para o computador com `git pull`.
- `git revert`: desfazer um commit **já enviado**, com um commit novo que o anula (o histórico não é apagado).
- **Releases:** a versão `v1.0` publicada no GitHub e no GitLab, com notas da versão.

**Comandos Git:**
```bash
git pull origin main
git push gitlab
git add .
git commit -m "Fase 8: README final e requirements.txt"
git push origin
git push gitlab
git revert HEAD --no-edit
git tag fase-08
git tag -a v1.0 -m "Versão 1.0"
git push origin fase-08
git push gitlab fase-08
git push origin v1.0
git push gitlab v1.0
```

---

## Bónus — Versão colorida ⚪

Mostrar o desenho com as cores da imagem no terminal (códigos ANSI e `convert("RGB")`).