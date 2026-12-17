import argparse, json, sys
from .core import chart_svg, curate, demo_payload
from .server import serve

TITLES = {"en": "ARA 1310 — Museum Curator (demo, 2026-12-17)",
          "pt": "ARA 1310 — Curador de Museus (demo, 2026-12-17)",
          "es": "ARA 1310 — Curador de Museos (demo, 2026-12-17)"}
LABELS = {"en": ("selected", "themes", "periods", "excluded", "reserve"),
          "pt": ("selecionadas", "temas", "períodos", "excluídas", "reservas"),
          "es": ("seleccionadas", "temas", "períodos", "excluidas", "reservas")}

def show(r, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for o in r["selected"]:
        print(f"{o['rank']}. {o['title']:<28} {o['theme']:<12} {o['period']:<20} "
              f"score {o['score']:.1f} (+{o['diversity_bonus']:.0f})")
        print(f"   {o['context'].get(lang, o['context']['en'])}")
    for o in r["excluded"]:
        print(f"✕ {o['title']:<28} {o['reason_text'].get(lang, o['reason_text']['en'])}")
    sel, th, pe, ex, res = LABELS.get(lang, LABELS["en"])
    print(f"{len(r['selected'])}/{r['slots']} {sel} · {th} {r['theme_coverage']['pct']}% · "
          f"{pe} {r['period_coverage']['pct']}% · {ex} {len(r['excluded'])} · {res} {len(r['reserve'])}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1310 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1310")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "curate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(curate(demo_payload()), a.lang); return 0
    if a.cmd == "curate":
        if not a.arg:
            print("usage: ara1310 curate exemplo/acervo.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(curate(data), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
