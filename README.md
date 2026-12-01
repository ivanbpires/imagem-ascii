# imagem-ascii ISTO É UM ERRO DE TESTE

Converte imagens em **arte ASCII** com Python: um desenho feito só com caracteres, que se pode mostrar no terminal, guardar num ficheiro ou colar dentro de um código.

```
                                .::::.      ....                                
                             .+%@@@@@@@%#*#%@@@@%+.                             
                         .:-*@@@@@@@@@@@@@@@@@@@@@@*:.                          
                      .+%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%=                      
                   --:@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=                     
                  #@%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@+-                   
                 :@@@@@@@@@@@@@@@%%@@@@@@@@@@@@@@@@@@@@@@@@@@%:                 
                :*@@@@@@@@@%*=:.   .:+%@@@@@@@@@@@@@@@@@@@@@@@+                 
               +@@@@@@@@@+:            .-+***=: :#@@@@@@@@@@@@#                 
              .@@@@@@@@%:                         :=*#*@@@@@@@@*                
               #@@@@@@@-                               +@@@@@@@@=               
               :@@@@@@@                                -@@@@@@@@:               
               -@@@@@@#                                 +@@@@@@+                
               *@@@@@%.  .-+##%%##*-      :*%@@@@@%%+:   =@@@@@=                
               =@@@@%. .*%%#++++*##=      :**=-::::=*%#.  =@@@@*                
                %@@@=  ==.          +:        .:::.   :   .@@@@=                
                :@@@-    .=+#@@@*+: +#      =+#@@@*++:    .@@@%                 
               -+*%@=    *- -%@# :- =#      : .*#*  :-    .@@*+++               
              =#:-:#+               +=                     @=:=:*+              
              #- -+%#                                      @%+: =#              
              +*   =@              ..    .:.              =@-   #+              
              .%:   @=             -=+==++=:              %%   -%               
               -%:  #@.      .:-=+*#%%*.+%%%%%##*+-      =@*  -%:               
                :*+:*@#    .*@@%%%@@@%*.=#%%%%##%@@#    -@@*-**.                
                  :=+@@#:  -@%+%%*======----::*@*.%%  :*@@@+-.                  
                     %@@@#=:#- -#*-.      .:-++:  .-+%@@@@%                     
                     -@@@@@@*.   .-========-:.    -%@@@@@@-                     
                      *@@@@@@%:     :==--=+=     =@@@@@@@*                      
                       +@@@@@@@=    .=%@@@+.   .*@@@@@@@+                       
                        :%@@@@@@%+-...%@@@+::=#@@@@@@@@=                        
                          =@@@@@@@@@@@@@@@@@@@@@@@@@@=#=                        
                           =@%@@@@@@@@@@@@@@@@@@@@@+. +*                        
                           .%.-#@@@@@@@@@@@@@@@@%+.   :%                        
                            %-  .=#%@@@@@@@@%#+-       *#-:                     
                           -%-      .::--::.           -@@@%*=:                 
                        -*%@@.                        :%@@@@@@@%#+-:.           
                    .-*@@@@@+                        -@@@@@@@@@@@@@@@%*+-.      
                 :+#@@@@@@@@-                      .*@@@@@@@@@@@@@@@@@@@@@%#=:  
             :=#@@@@@@@@@@@@#                    .+@@@@@@@@@@@@@@@@@@@@@@@@@@@%+
          -*%@@@@@@@@@@@@@@@@*.                -*@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
       :+%@@@@@@@@@@@@@@@@@@@@@+:          :=*%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
     :*@@@@@@@@@@@@@@@@@@@@@@@@@@%#*+++**%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    +@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
   *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
  *@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 -@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
 #@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
:@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
```

## Funcionalidades

- Menu para escolher a imagem da pasta `imagens/` pelo número.
- Largura à escolha (a altura é calculada sozinha, para manter a proporção).
- Modo para terminais de fundo claro.
- Guarda o desenho num `.txt` ou gera um `.py` com os `print(r"...")` prontos a colar noutro código.
- Pode ser usado como **biblioteca** dentro de outros programas.

## Instalação

1. Instala o [Python 3](https://www.python.org/downloads/).
2. Descarrega o projeto (botão **Code → Download ZIP**) ou clona-o:
   ```bash
   git clone https://github.com/ivanbpires/imagem-ascii.git
   cd imagem-ascii
   ```
3. Instala as bibliotecas necessárias:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Como usar

1. Coloca as tuas imagens na pasta `imagens/` (`.png`, `.jpg`, `.jpeg`, `.bmp`, `.gif` ou `.webp`).
2. Corre o programa e escolhe a imagem pelo número:
   ```bash
   python main.py
   ```
3. Escolhe a largura (Enter = 80) e diz se o teu terminal tem fundo claro.
4. Depois de ver o desenho, podes guardá-lo na pasta `saidas/`: num `.txt` ou num `.py` com os `print(r"...")` prontos a colar noutro código.

> **Dica:** as imagens com **alto contraste**, **um assunto só** e **fundo liso** dão os melhores resultados.

## Usar no teu próprio código

A conversão é uma função, `imagem_para_ascii`, que devolve o desenho como texto:

```python
from ascii_art import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")                    # largura 80
pequeno = imagem_para_ascii("imagens/carinha.png", largura=40)        # mais pequeno
claro = imagem_para_ascii("imagens/carinha.png", inverter=True)       # para fundo claro
blocos = imagem_para_ascii("imagens/carinha.png", caracteres=" ░▒▓█") # outros caracteres
print(desenho)
```

A altura é calculada automaticamente, para a imagem manter a proporção.

Também podes guardar o desenho ou transformá-lo em código Python:

```python
from ascii_art import desenho_para_codigo, guardar_texto, imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png", largura=40)
guardar_texto(desenho, "carinha.txt")
guardar_texto(desenho_para_codigo(desenho), "carinha.py")
```

## Estrutura do projeto

```
imagem-ascii/
├── ascii_art.py       → a biblioteca: imagem_para_ascii, guardar_texto, desenho_para_codigo
├── main.py            → o programa com o menu
├── imagens/           → as imagens a converter
├── requirements.txt   → bibliotecas necessárias (Pillow)
├── ROTEIRO.md         → como o projeto foi construído, fase a fase
└── LICENSE            → licença MIT
```

## Como foi construído

Este projeto foi feito em 8 fases, enquanto aprendia Python e Git. O percurso completo, com o que aprendi em cada fase e os comandos Git usados, está no [ROTEIRO.md](ROTEIRO.md). Cada fase tem uma tag (`fase-01` a `fase-08`) para ver o código como estava nesse momento.

## Créditos das imagens

- `carinha.png`: imagem de teste criada para este projeto.

## Licença

Distribuído sob a licença MIT. Consulta o ficheiro [LICENSE](LICENSE).

## Autor

Ivan Botelho — [GitHub](https://github.com/ivanbpires) · [GitLab](https://gitlab.com/ivanbpires)