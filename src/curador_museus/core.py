"""Core of ARA 1310 Museum Curator: select and contextualize collection objects."""
from collections import Counter

MIN_CONDITION = 40
THEME_BONUS = 12.0
PERIOD_BONUS = 8.0

def _num(obj, key):
    try:
        v = float(obj[key])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"object {obj.get('title','?')}: {key} must be a number 0-100")
    if not 0 <= v <= 100:
        raise ValueError(f"object {obj.get('title','?')}: {key} out of range 0-100")
    return v

def validate(payload):
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object {slots, objects}")
    slots = payload.get("slots")
    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
        raise ValueError("slots must be a positive integer")
    objects = payload.get("objects")
    if not isinstance(objects, list) or not objects:
        raise ValueError("objects must be a non-empty list")
    seen = set()
    for o in objects:
        if not isinstance(o, dict) or not str(o.get("title", "")).strip():
            raise ValueError("every object needs a title")
        if o["title"] in seen:
            raise ValueError(f"duplicate title: {o['title']}")
        seen.add(o["title"])
        for k in ("period", "theme"):
            if not str(o.get(k, "")).strip():
                raise ValueError(f"object {o['title']}: missing {k}")
        _num(o, "condition"); _num(o, "rarity")
        if "loanable" in o and not isinstance(o["loanable"], bool):
            raise ValueError(f"object {o['title']}: loanable must be boolean")
    return slots, objects

def score(obj):
    """Base score: rarity weighs a little more than condition."""
    return round(0.55 * float(obj["rarity"]) + 0.45 * float(obj["condition"]), 1)

def _context(obj, rank):
    loan = {"en": "available for loan" if obj.get("loanable", True) else "kept in-house (not loanable)",
            "pt": "disponível para empréstimo" if obj.get("loanable", True) else "mantida na casa (sem empréstimo)",
            "es": "disponible para préstamo" if obj.get("loanable", True) else "se queda en casa (sin préstamo)"}
    return {
        "en": f"Piece {rank}: “{obj['title']}” represents the {obj['theme']} theme in the {obj['period']} period "
              f"(condition {float(obj['condition']):.0f}/100, rarity {float(obj['rarity']):.0f}/100), {loan['en']}.",
        "pt": f"Peça {rank}: “{obj['title']}” representa o tema {obj['theme']} no período {obj['period']} "
              f"(condição {float(obj['condition']):.0f}/100, raridade {float(obj['rarity']):.0f}/100), {loan['pt']}.",
        "es": f"Pieza {rank}: «{obj['title']}» representa el tema {obj['theme']} en el período {obj['period']} "
              f"(condición {float(obj['condition']):.0f}/100, rareza {float(obj['rarity']):.0f}/100), {loan['es']}.",
    }

def curate(payload):
    slots, objects = validate(payload)
    enriched = [dict(o, loanable=o.get("loanable", True), score=score(o)) for o in objects]
    excluded, eligible = [], []
    for o in enriched:
        if float(o["condition"]) < MIN_CONDITION:
            excluded.append(dict(o, reason="conservation",
                reason_text={
                    "en": f"Excluded for conservation: condition {float(o['condition']):.0f}/100 is below the {MIN_CONDITION} minimum for display.",
                    "pt": f"Excluída por conservação: condição {float(o['condition']):.0f}/100 abaixo do mínimo {MIN_CONDITION} para exposição.",
                    "es": f"Excluida por conservación: condición {float(o['condition']):.0f}/100 por debajo del mínimo {MIN_CONDITION} para exhibición."}))
        else:
            eligible.append(o)
    # Greedy selection with diversity bonuses for unseen theme / period.
    selected, pool = [], list(eligible)
    seen_themes, seen_periods = set(), set()
    while pool and len(selected) < slots:
        def effective(o):
            return (round(o["score"] + (THEME_BONUS if o["theme"] not in seen_themes else 0)
                          + (PERIOD_BONUS if o["period"] not in seen_periods else 0), 1), o["score"])
        best = max(pool, key=lambda o: (effective(o),))
        # deterministic tie-break by title among equals
        top = effective(best)
        best = sorted([o for o in pool if effective(o) == top], key=lambda o: o["title"])[0]
        bonus = round(top[0] - best["score"], 1)
        rank = len(selected) + 1
        selected.append(dict(best, rank=rank, effective_score=top[0], diversity_bonus=bonus,
                             new_theme=best["theme"] not in seen_themes,
                             new_period=best["period"] not in seen_periods,
                             context=_context(best, rank)))
        seen_themes.add(best["theme"]); seen_periods.add(best["period"])
        pool.remove(best)
    reserve = sorted(pool, key=lambda o: (-o["score"], o["title"]))
    all_themes = sorted({o["theme"] for o in eligible})
    all_periods = sorted({o["period"] for o in eligible})
    def cov(seen, total):
        return {"covered": len(seen), "total": len(total),
                "pct": round(100 * len(seen) / len(total), 1) if total else 0.0,
                "missing": [x for x in total if x not in seen]}
    return {
        "agent": "ara1310", "date": "2026-12-17", "slots": slots,
        "objects_total": len(objects), "eligible": len(eligible),
        "selected": selected, "reserve": reserve,
        "excluded": sorted(excluded, key=lambda o: o["title"]),
        "theme_coverage": cov(seen_themes, all_themes),
        "period_coverage": cov(seen_periods, all_periods),
        "avg_score": round(sum(o["score"] for o in selected) / len(selected), 1) if selected else 0.0,
        "loanable_selected": sum(1 for o in selected if o["loanable"]),
        "by_theme_selected": dict(sorted(Counter(o["theme"] for o in selected).items())),
    }

def demo_payload():
    return {"slots": 5, "objects": [
        {"title": "Portrait of the Archivist", "period": "19th century", "theme": "portrait", "condition": 88, "rarity": 92, "loanable": True},
        {"title": "Harbor at Dawn", "period": "19th century", "theme": "landscape", "condition": 76, "rarity": 70, "loanable": True},
        {"title": "Bronze Cartographer", "period": "early 20th century", "theme": "sculpture", "condition": 95, "rarity": 84, "loanable": False},
        {"title": "Illuminated Tide Tables", "period": "18th century", "theme": "manuscript", "condition": 64, "rarity": 97, "loanable": True},
        {"title": "Silver Gelatin Street", "period": "mid 20th century", "theme": "photography", "condition": 91, "rarity": 58, "loanable": True},
        {"title": "Glazed River Vase", "period": "18th century", "theme": "ceramics", "condition": 82, "rarity": 66, "loanable": True},
        {"title": "Second Harbor Study", "period": "19th century", "theme": "landscape", "condition": 90, "rarity": 72, "loanable": True},
        {"title": "Fragile Silk Banner", "period": "early 20th century", "theme": "textile", "condition": 28, "rarity": 99, "loanable": False},
        {"title": "Studio Self-Portrait", "period": "mid 20th century", "theme": "portrait", "condition": 85, "rarity": 61, "loanable": True},
    ]}

def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def chart_svg(payload=None):
    r = curate(payload or demo_payload())
    sel = r["selected"]
    rows = []
    for i, o in enumerate(sel):
        y = 110 + i * 62
        w = o["score"] / 100 * 520
        rows.append(f'<rect x="300" y="{y}" width="520" height="34" rx="10" fill="#2a2418"/>')
        rows.append(f'<rect x="300" y="{y}" width="{w:.1f}" height="34" rx="10" fill="#f7ead0"/>')
        rows.append(f'<text x="40" y="{y+23}" font-family="monospace" font-size="15" fill="#fff7e0">{o["rank"]}. {_esc(o["title"])}</text>')
        rows.append(f'<text x="836" y="{y+23}" font-family="monospace" font-size="15" font-weight="700" fill="#ffe9a8">{o["score"]:.1f}</text>')
    h = 140 + len(sel) * 62
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {h}" role="img" aria-label="Selected pieces by score">',
        f'<rect width="920" height="{h}" fill="#14110b"/>',
        '<text x="40" y="52" font-family="monospace" font-size="24" font-weight="700" fill="#fff7e0">ARA 1310 — Selected pieces by score</text>',
        f'<text x="40" y="82" font-family="monospace" font-size="14" fill="#d8c9a3">themes {r["theme_coverage"]["covered"]}/{r["theme_coverage"]["total"]} · periods {r["period_coverage"]["covered"]}/{r["period_coverage"]["total"]} · excluded {len(r["excluded"])}</text>',
        *rows, "</svg>"]) + "\n"
