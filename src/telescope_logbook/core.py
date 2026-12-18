"""Core: observing-session log statistics (pure, testable)."""
from datetime import date

DEMO_SESSIONS = [{'date': '2026-12-02', 'target': 'Orion Nebula (M42)', 'seeing': 4, 'transparency': 5, 'durationMin': 95, 'magnification': 90, 'notes': 'Trapezium split cleanly; sketch of the wings.'}, {'date': '2026-12-05', 'target': 'Jupiter', 'seeing': 3, 'transparency': 4, 'durationMin': 60, 'magnification': 180, 'notes': 'Two belts, Io shadow transit near the limb.'}, {'date': '2026-12-07', 'target': 'Orion Nebula (M42)', 'seeing': 5, 'transparency': 5, 'durationMin': 120, 'magnification': 120, 'notes': 'Best night of the season; green tint visible.'}, {'date': '2026-12-09', 'target': '47 Tucanae', 'seeing': 4, 'transparency': 4, 'durationMin': 70, 'magnification': 110, 'notes': 'Core resolved to the center.'}, {'date': '2026-12-12', 'target': 'Saturn', 'seeing': 2, 'transparency': 3, 'durationMin': 40, 'magnification': 160, 'notes': 'Boiling image; Cassini division glimpsed twice.'}, {'date': '2026-12-15', 'target': 'Eta Carinae Nebula', 'seeing': 4, 'transparency': 5, 'durationMin': 105, 'magnification': 60, 'notes': 'Keyhole dark lane obvious; wide sketch.'}]

def _num(value, field, lo, hi):
    try:
        v = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field} must be a number")
    if not lo <= v <= hi:
        raise ValueError(f"{field} must be {lo}..{hi}")
    return v

def analyze(sessions):
    if not isinstance(sessions, list) or not sessions:
        raise ValueError("sessions must be a non-empty list")
    rows = []
    for s in sessions:
        if not isinstance(s, dict):
            raise ValueError("each session must be an object")
        target = str(s.get("target", "")).strip()
        if not target:
            raise ValueError("session target is required")
        try:
            day = date.fromisoformat(str(s.get("date", "")))
        except ValueError:
            raise ValueError("session date must be YYYY-MM-DD")
        seeing = _num(s.get("seeing"), "seeing", 1, 5)
        transparency = _num(s.get("transparency"), "transparency", 1, 5)
        duration = _num(s.get("durationMin"), "durationMin", 1, 24 * 60)
        magnification = _num(s.get("magnification", 0), "magnification", 0, 2000)
        quality = round((seeing + transparency) / 2 * 20, 1)  # 0..100
        rows.append({
            "date": day.isoformat(), "target": target, "seeing": seeing,
            "transparency": transparency, "durationMin": duration,
            "magnification": magnification, "quality": quality,
            "notes": str(s.get("notes", "")),
        })
    rows.sort(key=lambda r: r["date"])
    total_min = sum(r["durationMin"] for r in rows)
    best = max(rows, key=lambda r: (r["quality"], r["durationMin"]))
    by_target = {}
    for r in rows:
        t = by_target.setdefault(r["target"], [])
        t.append(r)
    targets = []
    for target, items in by_target.items():
        avg_seeing = round(sum(i["seeing"] for i in items) / len(items), 2)
        targets.append({
            "target": target, "sessions": len(items),
            "avgSeeing": avg_seeing, "avgSeeingPct": round(avg_seeing / 5 * 100, 1),
            "totalMin": sum(i["durationMin"] for i in items),
            "bestQuality": max(i["quality"] for i in items),
        })
    targets.sort(key=lambda t: (-t["sessions"], -t["bestQuality"], t["target"]))
    return {
        "sessions": len(rows),
        "totalHours": round(total_min / 60, 2),
        "avgSeeing": round(sum(r["seeing"] for r in rows) / len(rows), 2),
        "avgTransparency": round(sum(r["transparency"] for r in rows) / len(rows), 2),
        "bestSession": {"date": best["date"], "target": best["target"], "quality": best["quality"]},
        "targets": targets,
        "log": rows,
    }

def demo_sessions():
    return [dict(s) for s in DEMO_SESSIONS]

def chart_svg():
    """Deterministic bar chart: average seeing per target (demo log)."""
    res = analyze(demo_sessions())
    items = res["targets"][:6]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 420" font-family="sans-serif">',
             '<rect width="860" height="420" rx="24" fill="#070b14"/>',
             '<text x="36" y="52" fill="#eef4ff" font-size="26" font-weight="bold">Average seeing per target — demo log (1-5)</text>']
    for i, t in enumerate(items):
        y = 92 + i * 52
        w = t["avgSeeing"] / 5 * 380
        name = t["target"].replace("&", "&amp;")
        parts.append(f'<text x="36" y="{y + 18}" fill="#c9d6ee" font-size="16">{name}</text>')
        parts.append(f'<rect x="330" y="{y}" width="{w:.1f}" height="26" rx="13" fill="#f59e0b"/>')
        parts.append(f'<text x="{342 + w:.1f}" y="{y + 18}" fill="#eef4ff" font-size="16">{t["avgSeeing"]:.2f}</text>')
    parts.append("</svg>")
    return "".join(parts)
