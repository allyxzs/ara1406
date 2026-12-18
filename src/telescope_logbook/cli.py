import json
import sys
from . import __version__
from .core import analyze, chart_svg, demo_sessions
from .server import serve

TITLES = {
    "en": "ARA 1406 — Telescope Logbook (demo log, December 2026)",
    "pt": "ARA 1406 — Diário do Telescópio (diário demo, dezembro de 2026)",
    "es": "ARA 1406 — Diario del Telescopio (diario demo, diciembre de 2026)",
}

def _print(res, lang):
    print(TITLES.get(lang, TITLES["en"]))
    for r in res["log"]:
        print(f"- {r['date']}  {r['target']:<24} seeing {r['seeing']:.0f}/5  "
              f"transparency {r['transparency']:.0f}/5  {r['durationMin']:.0f} min  "
              f"{r['magnification']:.0f}x  quality {r['quality']:.0f}/100")
    b = res["bestSession"]
    print(f"{res['sessions']} sessions · {res['totalHours']} h total · "
          f"avg seeing {res['avgSeeing']}/5 · best: {b['target']} on {b['date']} ({b['quality']:.0f}/100)")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i + 1] in ("pt", "es"):
            lang = args[i + 1]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1406 {__version__}")
        elif cmd == "demo":
            _print(analyze(demo_sessions()), lang)
        elif cmd == "log":
            if len(args) < 2:
                print("usage: ara1406 log exemplo/sessions.json", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as f:
                data = json.load(f)
            _print(analyze(data["sessions"]), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | log <file.json> | grafico [out.svg] | serve | --version  [--lang en|pt|es]",
                  file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0
