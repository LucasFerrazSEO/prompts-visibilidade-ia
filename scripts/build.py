"""Build and validate the prompt library.

Reads data/biblioteca.json (the only source of truth) and:

- validates the templates, niches and extra prompts (unique ids, required
  fields, allowed intents, every slot filled, only the public markers
  {cidade}, {bairro} and {marca} left in the final text);
- expands every template for every niche and adds the niche's own prompts;
- writes data/prompts.csv and data/prompts.json (one row per prompt);
- rewrites the generated tables inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "biblioteca.json"
CSV_OUT = ROOT / "data" / "prompts.csv"
JSON_OUT = ROOT / "data" / "prompts.json"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("pt", "en", "es")
SLOTS = ("sing", "plur", "need", "service", "tipo")
PUBLIC_MARKERS = {"{cidade}", "{bairro}", "{marca}"}
MEASURES = {"recommendation", "source", "entity"}
ID_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
MARKER_RE = re.compile(r"\{[a-z_]+\}")

LABELS = {
    "head": {
        "en": "| Id | Intent | Measures | Prompt |",
        "pt": "| Id | Intenção | Mede | Prompt |",
        "es": "| Id | Intención | Mide | Prompt |",
    },
    "measures": {
        "recommendation": {"en": "recommendation", "pt": "recomendação", "es": "recomendación"},
        "source": {"en": "source", "pt": "fonte", "es": "fuente"},
        "entity": {"en": "entity", "pt": "entidade", "es": "entidad"},
    },
    "only_pt": {
        "en": "(Brazil only, no English version)",
        "pt": "",
        "es": "(solo Brasil, sin versión en español)",
    },
    "template_head": {
        "en": "| Id | Intent | Measures | Template |",
        "pt": "| Id | Intenção | Mede | Modelo |",
        "es": "| Id | Intención | Mide | Plantilla |",
    },
    "slot_head": {
        "en": "| Niche | {sing} | {plur} | {need} | {service} | {tipo} |",
        "pt": "| Nicho | {sing} | {plur} | {need} | {service} | {tipo} |",
        "es": "| Nicho | {sing} | {plur} | {need} | {service} | {tipo} |",
    },
    "summary_head": {
        "en": "| Section | Niche | Prompts |",
        "pt": "| Seção | Nicho | Prompts |",
        "es": "| Sección | Nicho | Prompts |",
    },
    "intent_head": {
        "en": "| Intent | Measures | Prompts |",
        "pt": "| Intenção | Mede | Prompts |",
        "es": "| Intención | Mide | Prompts |",
    },
    "excluded_head": {
        "en": "| Pattern | Why it is not in the library |",
        "pt": "| Padrão | Por que ficou de fora |",
        "es": "| Patrón | Por qué quedó fuera |",
    },
    "followup_head": {
        "en": "| Id | Follow-up prompt (same conversation) |",
        "pt": "| Id | Prompt de continuação (mesma conversa) |",
        "es": "| Id | Prompt de seguimiento (misma conversación) |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, text: str) -> None:
    if "|" in text:
        fail(f"{where}: text contains a pipe")
    if text != text.strip() or "  " in text:
        fail(f"{where}: extra spaces")
    left = set(MARKER_RE.findall(text)) - PUBLIC_MARKERS
    if left:
        fail(f"{where}: unfilled markers {sorted(left)}")


def fill(template: str, slots: dict) -> str:
    out = template
    for key in SLOTS:
        out = out.replace("{" + key + "}", slots[key])
    return out


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    intents = data["intents"]
    cats = data["categories"]
    for key, it in intents.items():
        if it["measures"] not in MEASURES:
            fail(f"intent {key}: measures {it['measures']!r} not in {sorted(MEASURES)}")
    seen_t: set[str] = set()
    for t in data["templates"]:
        if t["id"] in seen_t:
            fail(f"duplicate template id {t['id']}")
        seen_t.add(t["id"])
        if t["intent"] not in intents:
            fail(f"template {t['id']}: intent {t['intent']!r} not declared")
        if not t["id"].startswith(t["intent"] + "-"):
            fail(f"template {t['id']}: id must start with its intent")
        for lang in LANGS:
            if not t.get(lang):
                fail(f"template {t['id']}: missing text in {lang}")
    seen_n: set[str] = set()
    for n in data["niches"]:
        if n["id"] in seen_n:
            fail(f"duplicate niche id {n['id']}")
        seen_n.add(n["id"])
        if not ID_RE.fullmatch(n["id"]):
            fail(f"{n['id']}: id must be kebab-case")
        if n["category"] not in cats:
            fail(f"{n['id']}: category {n['category']!r} not declared")
        for lang in LANGS:
            if not n["label"].get(lang):
                fail(f"{n['id']}: missing label in {lang}")
            for key in SLOTS:
                if not n["slots"][lang].get(key):
                    fail(f"{n['id']}: missing slot {key} in {lang}")
                if "|" in n["slots"][lang][key]:
                    fail(f"{n['id']}: slot {key} in {lang} contains a pipe")
        for i, x in enumerate(n["extras"], 1):
            if x["intent"] not in intents:
                fail(f"{n['id']} extra {i}: intent {x['intent']!r} not declared")
            if not x.get("pt"):
                fail(f"{n['id']} extra {i}: missing text in pt")
            if (x.get("en") is None) != (x.get("es") is None):
                fail(f"{n['id']} extra {i}: en and es must both exist or both be null")
    for f in data["followups"]:
        for lang in LANGS:
            if not f.get(lang):
                fail(f"followup {f['id']}: missing text in {lang}")
    for e in data["excluded"]:
        for lang in LANGS:
            if not e["pattern"].get(lang) or not e["reason"].get(lang):
                fail(f"excluded entry: missing text in {lang}")
            check_text("excluded", e["reason"][lang])
    return data


def expand(data: dict) -> list[dict]:
    rows: list[dict] = []
    order = {k: i for i, k in enumerate(data["intents"])}
    for n in data["niches"]:
        items: list[dict] = []
        for t in data["templates"]:
            items.append({
                "id": f"{n['id']}-{t['id']}",
                "niche": n["id"],
                "category": n["category"],
                "intent": t["intent"],
                "measures": data["intents"][t["intent"]]["measures"],
                "origin": "template",
                "template": t["id"],
                "pt": fill(t["pt"], n["slots"]["pt"]),
                "en": fill(t["en"], n["slots"]["en"]),
                "es": fill(t["es"], n["slots"]["es"]),
            })
        counter: dict[str, int] = {}
        for x in n["extras"]:
            counter[x["intent"]] = counter.get(x["intent"], 0) + 1
            items.append({
                "id": f"{n['id']}-{x['intent']}-x{counter[x['intent']]}",
                "niche": n["id"],
                "category": n["category"],
                "intent": x["intent"],
                "measures": data["intents"][x["intent"]]["measures"],
                "origin": "niche",
                "template": "",
                "pt": x["pt"],
                "en": x.get("en") or "",
                "es": x.get("es") or "",
            })
        items.sort(key=lambda r: (order[r["intent"]], r["origin"] != "template", r["id"]))
        rows.extend(items)
    seen: set[str] = set()
    for r in rows:
        if r["id"] in seen:
            fail(f"duplicate prompt id {r['id']}")
        seen.add(r["id"])
        for lang in LANGS:
            if r[lang]:
                check_text(f"{r['id']} ({lang})", r[lang])
        if r["measures"] != "entity" and "{marca}" in r["pt"]:
            fail(f"{r['id']}: brand marker outside the entity group")
        if r["measures"] == "entity" and "{marca}" not in r["pt"]:
            fail(f"{r['id']}: entity prompt without the brand marker")
    return rows


def markers_of(text: str) -> str:
    return " ".join(m for m in ("{cidade}", "{bairro}", "{marca}") if m in text)


def build_csv(data: dict, rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "niche", "category", "intent", "measures", "origin", "template",
                "markers", "prompt_pt", "prompt_en", "prompt_es", "version"])
    for r in rows:
        w.writerow([r["id"], r["niche"], r["category"], r["intent"], r["measures"], r["origin"],
                    r["template"], markers_of(r["pt"]), r["pt"], r["en"], r["es"], data["version"]])
    return buf.getvalue()


def build_json(data: dict, rows: list[dict]) -> str:
    out = {
        "version": data["version"],
        "created": data["created"],
        "license": "CC-BY-4.0",
        "source": "data/biblioteca.json",
        "count": len(rows),
        "prompts": [
            {
                "id": r["id"], "niche": r["niche"], "category": r["category"],
                "intent": r["intent"], "measures": r["measures"], "origin": r["origin"],
                "template": r["template"] or None, "markers": markers_of(r["pt"]).split() or [],
                "prompt": {"pt": r["pt"], "en": r["en"] or None, "es": r["es"] or None},
            }
            for r in rows
        ],
    }
    return json.dumps(out, ensure_ascii=False, indent=2) + "\n"


def tables(data: dict, rows: list[dict], lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    intents = data["intents"]
    ms = LABELS["measures"]
    for n in data["niches"]:
        lines = [LABELS["head"][lang], "|---|---|---|---|"]
        for r in rows:
            if r["niche"] != n["id"]:
                continue
            text = r[lang] or f"{r['pt']} {LABELS['only_pt'][lang]}".strip()
            lines.append(f"| `{r['id']}` | {intents[r['intent']][lang]} | {ms[r['measures']][lang]} | {text} |")
        out[f"niche:{n['id']}"] = "\n".join(lines)
    t_lines = [LABELS["template_head"][lang], "|---|---|---|---|"]
    for t in data["templates"]:
        m = intents[t["intent"]]["measures"]
        t_lines.append(f"| `{t['id']}` | {intents[t['intent']][lang]} | {ms[m][lang]} | {t[lang]} |")
    out["templates"] = "\n".join(t_lines)
    s_lines = [LABELS["slot_head"][lang], "|---|---|---|---|---|---|"]
    for n in data["niches"]:
        s = n["slots"][lang]
        s_lines.append(f"| {n['label'][lang]} | {s['sing']} | {s['plur']} | {s['need']} | {s['service']} | {s['tipo']} |")
    out["slots"] = "\n".join(s_lines)
    f_lines = [LABELS["followup_head"][lang], "|---|---|"]
    for f in data["followups"]:
        f_lines.append(f"| `{f['id']}` | {f[lang]} |")
    out["followups"] = "\n".join(f_lines)
    ex = [LABELS["excluded_head"][lang], "|---|---|"]
    for e in data["excluded"]:
        ex.append(f"| {e['pattern'][lang]} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(ex)
    sm = [LABELS["summary_head"][lang], "|---|---|---|"]
    for key, cat in data["categories"].items():
        for n in data["niches"]:
            if n["category"] != key:
                continue
            count = sum(1 for r in rows if r["niche"] == n["id"])
            sm.append(f"| {cat[lang]} | {n['label'][lang]} | {count} |")
    sm.append(f"| **Total** | **{len(data['niches'])}** | **{len(rows)}** |")
    out["summary"] = "\n".join(sm)
    it = [LABELS["intent_head"][lang], "|---|---|---|"]
    for key, i in intents.items():
        count = sum(1 for r in rows if r["intent"] == key)
        it.append(f"| {i[lang]} | {ms[i['measures']][lang]} | {count} |")
    out["intents"] = "\n".join(it)
    return out


def render_readme(text: str, blocks: dict[str, str], path: Path) -> str:
    for name, body in blocks.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    rows = expand(data)
    outputs = {CSV_OUT: build_csv(data, rows), JSON_OUT: build_json(data, rows)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), tables(data, rows, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(rows)} prompts, {len(data['niches'])} niches, {len(data['templates'])} templates"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
