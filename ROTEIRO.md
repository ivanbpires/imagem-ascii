# 🗺️ Roteiro do projeto `imagem-ascii`

Este ficheiro é o **diário de bordo** do projeto: mostra como ele foi construído, fase a fase, enquanto aprendia **Python** e **Git**.

**Repositórios:** [GitHub](https://github.com/ivanbpires/imagem-ascii) · [GitLab](https://gitlab.com/ivanbpires/imagem-ascii)

Cada fase termina com um commit e uma tag (`fase-01`, `fase-02`, ...). Para ver o código exatamente como estava numa fase, abre a tag no GitHub/GitLab ou corre `git checkout fase-03`.

## Visão geral

| Fase | Python | Git | Estado |
|---|---|---|---|
| 0 | — | Contas, `git config`, repositórios vazios no GitHub e no GitLab | ✅ |
| 1 | Estrutura do projeto e README inicial | `init`, `add`, `commit`, primeiro `push` para os dois | ✅ |
| 2 | O conversor a funcionar (imagem fixa) | `status` e `diff` | ✅ |
| 3 | Função que devolve o texto | Mensagens de commit e `log` | ✅ |
| 4 | Largura e proporção como parâmetros | `restore` (desfazer antes do commit) | ⬜ |
| 5 | Módulo `ascii_art.py` + `main.py` + `if __name__` | Mover ficheiros e `.gitignore` | ⬜ |
| 6 | Menu para escolher a imagem | Branches e `merge` | ⬜ |
| 7 | Tratamento de erros (`try/except`) | Branch + merge (outra vez) | ⬜ |
| 8 | Inverter o brilho e escolher os caracteres | Tags: versão `v0.1` | ⬜ |
| 9 | Guardar o resultado num `.txt` | Ignorar ficheiros gerados | ⬜ |
| 10 | Gerar `print(r"...")` prontos a colar | Issues | ⬜ |
| 11 | Versão colorida (ANSI) | `revert` | ⬜ |
| 12 | README final, `requirements.txt`, licença | Release `v1.0` | ⬜ |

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