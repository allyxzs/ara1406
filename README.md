**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 1406 — Telescope Logbook

> A brass-bound observing desk that totals your hours, seeing and favorite targets.

## What it does

Feed it observing sessions (date, target, seeing and transparency 1–5, duration, magnification, sketch notes) and it computes total hours, average seeing, the best session, a per-target ranking and a quality score for every night.

- Session log with seeing/transparency 1–5
- Total hours, averages and best-night pick
- Per-target ranking with quality scores
- Trilingual UI (EN/PT/ES), local-first, zero dependencies (Python stdlib)

![print](assets/print.png)

## Demo (deterministic, offline)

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

## Run it

```console
./bin/ara1406 demo
./bin/ara1406 log exemplo/sessions.json
./bin/ara1406 serve   # http://127.0.0.1:14060
```

Then open <http://127.0.0.1:14060> — English by default, with PT/ES
selector (preference saved in your browser).

## Local API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI (EN default, PT, ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1406","porta":14060}` |
| `GET /api/demo` | Deterministic demo result as JSON |
| `POST /api/log` | Main computation with your JSON |

Example input: [`exemplo/sessions.json`](exemplo/sessions.json).

## Tests

```console
make check
```

## Privacy

Everything runs on your machine: the server binds only to `127.0.0.1:14060`, there is no telemetry, no CDN and no external network call. Your inputs never leave the computer.

## Honest limits

Seeing/transparency are your own estimates; the logbook organizes them, it does not measure the sky. Your notes stay on this computer.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
