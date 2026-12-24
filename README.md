# De Longe é Bonita

Tirinhas animadas do canal [@delongeebonita](https://www.youtube.com/@delongeebonita): dois aliens observam a Terra e tentam entender os humanos.

- `videos/` vídeos prontos para o Shorts (1080x1920)
- `tirinhas/` as mesmas histórias em 3 quadros
- `identidade/` logo, foto e capa do canal
- `codigo/` desenho e animação

## Gerar um vídeo

Requisitos: Python com `numpy`, `pillow` e `opencv-python-headless`, e o `ffmpeg`.
As histórias ficam no dicionário `ST` de `codigo/serie.py`: falas em `t` e expressões dos aliens em `a` e `b`.

```
cd codigo
python3 serie.py natal test   # gera t_natal.png, só para conferir
python3 serie.py natal        # gera video-natal.mp4
```

Fonte Patrick Hand sob licença própria (ver `codigo/`). Mapa: Natural Earth, domínio público.
