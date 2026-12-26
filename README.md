# Previsões tecnológicas para educação e trabalho

Apresentação interativa "O mundo que a tecnologia desenha", do Professor Lobão (Mais Geo): 30 slides de aula, um superquiz de 10 questões e a finalização.

## Como abrir

Baixe `aula-tecnologia.html` e abra em qualquer navegador.

## Como editar

Altere `src.html` e gere o arquivo de novo (só precisa de Python 3):

```
python3 build.py
```

## Arquivos

- `aula-tecnologia.html`: a aula pronta. É gerada pelo `build.py`, não edite direto.
- `index.html`: página de entrada do site, leva direto para a aula.
- `src.html`: textos, questões, visual e interações. É aqui que se edita.
- `assets/`: avatar, logo e pontos do globo (derivados do Natural Earth, via `world-atlas`).
- `assets/ilustracoes/`: ilustrações do [unDraw](https://undraw.co/license), de Katerina Limpitsouni, com cores adaptadas.
- `assets/fotos/`: fotos do Wikimedia Commons. Autor, licença e página de cada uma estão em `fotos.json` e no índice da aula.
- `build.py`: junta tudo em um único HTML.

## Atalhos

Setas ou clique nas bordas da tela para navegar, A a E para responder, F tela cheia, D dica, I índice e fontes, S som.
