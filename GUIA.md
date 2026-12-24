# Guia da série

## Conceito
Dois aliens olham a Terra de suas naves. Três quadrinhos, filosofia com humor **ácido**, crítica à humanidade.
O leitor deve terminar se questionando. O último quadrinho é sempre o mais forte.

- **Alien 1**: cabeça comprida, nave da esquerda. Encantado, curioso, ingênuo. Abre a história.
- **Alien 2**: cabeça achatada, nave da direita. Seco, cético. Dá o golpe final.
- **Terra**: só fala no formato alternativo. Entediada, irônica, sem pressa.

## Formatos
1. **Com silêncio**: Q1 alien 1 fala; Q2 ninguém fala, só olhares e expressões; Q3 alien 2 fala.
2. **A Terra responde**: Q1 alien 1 fala com a Terra; Q2 alien 2 pergunta; Q3 a Terra responde.

## O que nunca muda
Cena fixa: mesmas naves, mesmo enquadramento, sem close, sem objetos extras. Só mudam as falas e as expressões.
Logo por 3 segundos no final (o código já faz).

## Como é uma boa piada
- A frase final muda o sentido da primeira. Curta: de preferência até 7 palavras.
- Parte de algo que todo mundo vive (tempo, trabalho, dinheiro, celular, solidão, fama, guerra, lixo, fila, pressa).
- Pergunta ou constatação, nunca sermão nem moral explicada.
- Alvo é o comportamento humano em geral. Nada de pessoas reais, partidos, religiões, marcas, tragédias recentes,
  suicídio, nem piada sobre grupo de pessoas.
- Fatos e números citados precisam ser verdadeiros. Confira.
- Não repetir ideia, tema ou frase final de `calendario.json`. Não copiar piada ou frase conhecida.
- Escreva pelo menos 10 ideias, descarte as óbvias e fique com as melhores.

## Código
Cada história é uma entrada em `ST`, em `codigo/serie.py`:

`'nome':dict(m=..., a=[Q1,Q2,Q3], b=[Q1,Q2,Q3], t=[Q1,Q2,Q3])`

- `t`: falas; `|` quebra a linha; `None` no Q2 é o silêncio. Até 3 linhas de cerca de 20 letras.
- `m`: só no formato da Terra: `'smile'` ou `'flat'`, a boca dela no final.
- `a` é o alien 1 e `b` o alien 2. Cada expressão é `(olhar, pálpebra, sobrancelha, boca, tamanho dos olhos)`:
  - olhar: `E1`/`E2` para a Terra, `A1`/`A2` para o outro alien, `D1`/`D2` para a Terra logo abaixo, ou um par (x, y) de -1 a 1
  - pálpebra: 0 aberta, .25 entediada, .46 cansada
  - sobrancelha: `None`, `'up'`, `'sad'`, `'mad'`, `'raise'` (só alien 2)
  - boca: `'talk'`, `'talkflat'` (de quem fala no quadro), `'smile'`, `'sad'`, `'flat'`, `'o'`, `'crook'`
  - tamanho: 1 normal, até 1.18 para susto

Requisitos: `pip install --break-system-packages numpy pillow opencv-python-headless`, e `ffmpeg`. Rode de dentro de `codigo/`:
`python3 serie.py nome test` gera `t_nome.png` para conferir; `python3 serie.py nome` gera o vídeo. Mova o vídeo para `videos/`.

## Calendário
`calendario.json` é a fonte da verdade. `publicados_ou_agendados` guarda data, hora, vídeo e o id do YouTube.
`estoque` são vídeos prontos ainda sem data; `reservado_para` indica que só servem para aquele dia.
`propostas` guarda o que foi mostrado e a situação: `aguardando`, `aprovado`, `recusado`.

## Textos do YouTube
**Regra do título (definida pelo dono do canal):** curto e sem entregar a piada. O título nunca revela, repete nem insinua
a fala do último quadrinho. Use o começo da história ou o tema. Certo: "Hoje é amor ao próximo 👽🎄".
Errado: "Hoje é amor ao próximo. E amanhã?". Com 👽 e no máximo mais um emoji.

A descrição também não entrega o final. Uma ou duas frases e
`#shorts #tirinha #humor` (até 4 hashtags). Não é conteúdo para crianças.

## Limite de envios (visto em 24/12/2026)
O plano de teste do Windsor aceita só 1 envio de vídeo ao YouTube por dia para a equipe toda; a conta zera às 5h de Brasília
(meia-noite do Pacífico). Os planos pagos aceitam mais. Enquanto valer: envie o vídeo das 12h, peça ao dono para subir o das 19h
pelo app do YouTube (mande o arquivo, título e descrição) e não insista depois da recusa.
