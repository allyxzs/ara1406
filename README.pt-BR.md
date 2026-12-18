[English](README.md) · **Português** · [Español](README.es.md)

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 1406 — Diário do Telescópio

> Uma escrivaninha de observação com latão que soma suas horas, seeing e alvos favoritos.

## O que faz

Alimente com sessões de observação (data, alvo, seeing e transparência 1–5, duração, ampliação, notas de desenho) e ele calcula horas totais, seeing médio, a melhor sessão, ranking por alvo e nota de qualidade de cada noite.

- Registro de sessões com seeing/transparência 1–5
- Horas totais, médias e melhor noite
- Ranking por alvo com notas de qualidade
- Interface trilíngue (EN/PT/ES), local-first, zero dependências (stdlib Python)

![print](assets/print.png)

## Demo (determinística, offline)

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

## Como rodar

```console
./bin/ara1406 demo
./bin/ara1406 log exemplo/sessions.json
./bin/ara1406 serve   # http://127.0.0.1:14060
```

Then open <http://127.0.0.1:14060> — English by default, with PT/ES
selector (preference saved in your browser).

## API local

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue (EN padrão, PT, ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1406","porta":14060}` |
| `GET /api/demo` | Resultado da demo determinística em JSON |
| `POST /api/log` | Cálculo principal com o seu JSON |

Example input: [`exemplo/sessions.json`](exemplo/sessions.json).

## Testes

```console
make check
```

## Privacidade

Tudo roda na sua máquina: o servidor escuta só em `127.0.0.1:14060`, sem telemetria, sem CDN e sem chamadas externas. Suas entradas nunca saem do computador.

## Limites honestos

Seeing/transparência são suas estimativas; o diário organiza, não mede o céu. Suas notas ficam neste computador.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
