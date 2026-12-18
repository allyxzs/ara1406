[English](README.md) · [Português](README.pt-BR.md) · **Español**

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 1406 — Diario del Telescopio

> Un escritorio de observación con latón que suma tus horas, seeing y objetivos favoritos.

## Qué hace

Aliméntalo con sesiones de observación (fecha, objetivo, seeing y transparencia 1–5, duración, aumento, notas de dibujo) y calcula horas totales, seeing medio, la mejor sesión, ranking por objetivo y nota de calidad de cada noche.

- Registro de sesiones con seeing/transparencia 1–5
- Horas totales, promedios y mejor noche
- Ranking por objetivo con notas de calidad
- Interfaz trilingüe (EN/PT/ES), local-first, cero dependencias (stdlib Python)

![print](assets/print.png)

## Demo (determinista, sin conexión)

```console
$ ./bin/ara1406 demo
ARA 1406 — Telescope Logbook (demo log, December 2026)
- 2026-12-02  Orion Nebula (M42)       seeing 4/5  transparency 5/5  95 min  90x  quality 90/100
- 2026-12-05  Jupiter                  seeing 3/5  transparency 4/5  60 min  180x  quality 70/100
- 2026-12-07  Orion Nebula (M42)       seeing 5/5  transparency 5/5  120 min  120x  quality 100/100
- 2026-12-09  47 Tucanae               seeing 4/5  transparency 4/5  70 min  110x  quality 80/100
- 2026-12-12  Saturn                   seeing 2/5  transparency 3/5  40 min  160x  quality 50/100
- 2026-12-15  Eta Carinae Nebula       seeing 4/5  transparency 5/5  105 min  60x  quality 90/100
6 sessions · 8.17 h total · avg seeing 3.67/5 · best: Orion Nebula (M42) on 2026-12-07 (100/100)
```

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```console
./bin/ara1406 demo
./bin/ara1406 log exemplo/sessions.json
./bin/ara1406 serve   # http://127.0.0.1:14060
```

Then open <http://127.0.0.1:14060> — English by default, with PT/ES
selector (preference saved in your browser).

## API local

| Ruta | Descripción |
|---|---|
| `GET /` | Interfaz web trilingüe (EN por defecto, PT, ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1406","porta":14060}` |
| `GET /api/demo` | Resultado de la demo determinista en JSON |
| `POST /api/log` | Cálculo principal con tu JSON |

Example input: [`exemplo/sessions.json`](exemplo/sessions.json).

## Pruebas

```console
make check
```

## Privacidad

Todo corre en tu máquina: el servidor escucha solo en `127.0.0.1:14060`, sin telemetría, sin CDN y sin llamadas externas. Tus datos nunca salen de la computadora.

## Límites honestos

Seeing/transparencia son tus estimaciones; el diario organiza, no mide el cielo. Tus notas quedan en esta computadora.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
