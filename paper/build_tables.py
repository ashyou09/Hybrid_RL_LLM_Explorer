"""Write the paper's tables and in-text numbers from the result files.

    python paper/build_tables.py --provider claude-manual      # or groq, after running the levels

Everything goes to paper/generated/. No number in main.tex is typed by hand: the text uses
\\V{key} for values and fails to compile if a key is missing.
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from research import stats  # noqa: E402

RESULTS = HERE.parent / "results"
OUT = HERE / "generated"
FAMILIES = {"level1": "Heat only", "intuitive": "Intuitive", "counter": "Counter-intuitive", "surprise": "Surprise"}


class Source:
    def __init__(self, tag: str):
        self.tag = tag

    def __call__(self, level: int, name: str, llm: bool = True):
        return json.loads((RESULTS / f"level_{level}" / "tables" / f"{name}{'.' + self.tag if llm else ''}.json").read_text())


def pct(s, ci=False) -> str:
    out = f"{s['mean'] * 100:.1f}"
    return out + (f" {{\\tiny[{s['ci95'][0] * 100:.0f}, {s['ci95'][1] * 100:.0f}]}}" if ci else "")


def num(s, d=1) -> str:
    return f"{s['mean']:.{d}f}"


def diff(t, k=100, d=1) -> str:
    lo, hi = t["ci95"]
    return f"${t['diff'] * k:+.{d}f}$ [${lo * k:+.{d}f}$, ${hi * k:+.{d}f}$]"


def p(x) -> str:
    return "$<$0.001" if x < 0.001 else f"{x:.3f}"


def table(name: str, cols: str, head: list[str], rows: list) -> None:
    lines = [f"\\begin{{tabular}}{{{cols}}}", "\\toprule", " & ".join(head) + " \\\\", "\\midrule"]
    lines += ["\\midrule" if r is None else " & ".join(r) + " \\\\" for r in rows]
    (OUT / f"{name}.tex").write_text("\n".join(lines + ["\\bottomrule", "\\end{tabular}"]) + "\n")


def gains(twelve: dict, real: dict, lit: dict) -> None:
    """How much the hybrid gains over memory alone: the simulated error curve, and where real models fall."""
    from research.levels.common import axes, finish
    memory = [s for s in twelve["data"]["village | memory | 0.0"]["success"]["per_seed"]]
    fig, axs = axes(1, width=6.0, height=3.6)
    ax = axs[0]
    xs, ts = [], []
    for k, d in twelve["data"].items():
        if k.startswith("village | hybrid all"):
            xs.append(float(k.split(" | ")[2]) * 100)
            ts.append(stats.paired_test(d["success"]["per_seed"], memory))
    ax.plot(xs, [t["diff"] * 100 for t in ts], color="#257de0", linewidth=2)
    ax.fill_between(xs, [t["ci95"][0] * 100 for t in ts], [t["ci95"][1] * 100 for t in ts], color="#257de0", alpha=0.15, linewidth=0)
    ax.text(5.5, 8.4, "simulated, random mistakes", fontsize=9, color="#333333")
    sys_x = [10, 20, 30]
    sys_t = [next(t for k, t in lit["exploratory"].items() if k == f"{x}% systematic: hybrid − memory only") for x in sys_x]
    ax.errorbar(sys_x, [t["diff"] * 100 for t in sys_t], yerr=[[(t["diff"] - t["ci95"][0]) * 100 for t in sys_t], [(t["ci95"][1] - t["diff"]) * 100 for t in sys_t]],
                fmt="^--", color="#6b7280", linewidth=1.2, markersize=6, label="simulated, systematic mistakes")
    for (name, r), marker in zip(real.items(), "osDPXv*"):
        t = next(t for k, t in r["registered"].items() if k.startswith("H1"))
        x = r["reading"]["wrong"] * 100
        ax.plot([x, x], [v * 100 for v in t["ci95"]], color="#191919", linewidth=1.2, zorder=3)
        ax.plot(x, t["diff"] * 100, marker, color="#c2410c", markersize=8, markeredgecolor="white", zorder=4, label=f"{name} (real, blind)", linestyle="none")
    ax.axhline(0, color="#666666", linewidth=1, linestyle="--")
    ax.set(xlabel="rule\u2013tile matches the reader gets wrong (%)", ylabel="hybrid \u2212 memory only (points)")
    ax.legend(frameon=False, fontsize=9)
    finish(fig, OUT / "fig_real.png")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="claude-manual", help="file tag of the results to use")
    tag = ap.parse_args().provider
    OUT.mkdir(exist_ok=True)
    get, V = Source(tag), {}

    # ── recall: shields in four world families (Level 7) ──
    base = get(7, "baselines")
    fam = base["data"]["families"]
    names = {"none": "No help", "lookup": "Memory of exact killers", "embedding": "Similar name, fixed threshold",
             "tuned": "Similarity, best threshold$^\\ast$", "nearest": "Nearest experience", "linear": "Linear classifier",
             "llm_prior": "LLM, common sense only$^\\dagger$", "llm_rules": "LLM + experience$^\\dagger$", "oracle": "Perfect knowledge"}
    table("shields", "lcccc", ["Shield", *FAMILIES.values()],
          [r for n, label in names.items() for r in ([None] if n in ("llm_prior", "oracle") else []) + [
              [label] + [f"{pct(fam[f][n]['success'], True)} / {pct(fam[f][n]['death'])}" for f in FAMILIES]]])
    for f in FAMILIES:
        for n in names:
            V[f"{f}-{n}"] = pct(fam[f][n]["success"])
            V[f"{f}-{n}-death"] = pct(fam[f][n]["death"])
    T7 = base["data"]["tests"]
    for key, start in {"l7h2": "H2", "l7h3": "H3"}.items():
        t = next(v for k, v in T7.items() if k.startswith(start))
        V[key], V[key + "p"] = diff(t), p(t["p_holm"])
    V["l7h1p"] = p(max(v["p_holm"] for k, v in T7.items() if k.startswith("H1")))
    budget = get(7, "experience_budget")["data"]
    table("budget", "l" + "ccc" * 1, ["Deaths seen", "Nearest experience", "Linear classifier", "LLM + experience$^\\dagger$"],
          [[b] + [pct(budget["surprise"][b][n]["success"], True) for n in ("nearest", "linear", "llm_rules")] for b in budget["surprise"]])
    for b, d in budget["surprise"].items():
        for n in ("nearest", "llm_rules"):
            V[f"b{b}-{n}"] = pct(d[n]["success"])
    rs = get(7, "random_splits", False)["data"]
    for k in "123":
        V[f"auroc{k}"] = num(rs[k]["description auroc"], 2)
    l1 = get(1, "embedding_threshold", False)["data"]
    V["l1-auroc-name"] = f"{l1['name']['auroc'] if not isinstance(l1['name']['auroc'], dict) else l1['name']['auroc']['mean']:.2f}"

    # ── verification (Levels 3 and 8) ──
    ver, cheap = get(3, "verification_methods")["data"], get(8, "cheaper_tests")["data"]
    c8 = cheap["claims"]
    lab = {"separate": "Outcome test, one claim at a time", "pooled": "Outcome test, pooled", "guarded": "Outcome test, pooled + guarded"}
    rows = [["Return test, 160 paired episodes"] + [x for f in ("intuitive", "counter") for x in
            (pct(ver[f]["return-160"]["right"]), num(ver[f]["return-160"]["deaths"]))] + ["--", "--"]]
    rows += [[lab[m]] + [x for f in ("intuitive", "counter", "surprise") for x in (pct(c8[f][m]["right"]), num(c8[f][m]["deaths"]))] for m in lab]
    table("verify", "lcccccc", ["", "\\multicolumn{2}{c}{Intuitive}", "\\multicolumn{2}{c}{Counter-int.}", "\\multicolumn{2}{c}{Surprise} \\\\ Test & right & deaths & right & deaths & right & deaths"], rows)
    for f in ver:
        V[f"return-wrong-{f}"] = pct(ver[f]["return-160"]["wrong"])
    for f in c8:
        for m in lab:
            V[f"{m}-{f}"] = num(c8[f][m]["deaths"])
    noise = get(3, "noisy_memory")["data"]
    for f in ("intuitive", "counter"):
        t = next(v for k, v in noise["tests"].items() if k.startswith(f"{f}, 30%") and "S5 · Truth Filter −" in k)
        V[f"filter30-{f}"], V[f"filter30p-{f}"] = diff(t), p(t["p_holm"])
    for m, d in cheap["village"].items():
        V[f"v8-{m}"], V[f"v8-{m}-deaths"] = pct(d["success_mean"]), num(d["deaths_with_probes_per_agent"])

    # ── when to think (Level 4) ──
    trig = get(4, "triggers")["data"]["families"]
    V["calls-mem"] = f"{trig['intuitive']['E2 every step | memory=True']['calls_per_100']['mean']:.0f}"
    V["calls-nomem"] = f"{trig['intuitive']['E2 every step | memory=False']['calls_per_100']['mean']:.0f}"

    # ── sharing (Levels 5, 6, 9) ──
    five = get(5, "sharing")["data"]
    V["safe-alone"], V["safe-share"] = (num(five["liars"]["0"][m]["rounds_to_safe"]) for m in ("alone", "share"))
    V["safe-p"] = p(five["tests"]["all honest, rounds until safe: share − alone"]["p_holm"])
    v6 = get(6, "village")["data"]["data"]
    lab6 = {"alone": "No sharing", "all": "Share everything", "random": "2 packets per round, random", "sharescore": "2 packets per round, scored",
            "liars": "\\quad with 20\\% liars", "liars+filter": "\\quad with 20\\% liars, tested rules + trust"}
    table("village", "lcccr", ["20 agents", "Success", "Redundant deaths", "All deaths", "Bytes"],
          [[t, pct(v6[f"{m} N=20"]["success_mean"], True), num(v6[f"{m} N=20"]["redundant_per_agent"]),
            num(v6[f"{m} N=20"]["deaths_with_probes_per_agent"]), f"{v6[f'{m} N=20']['bytes']['mean']:,.0f}"] for m, t in lab6.items()])
    for m in lab6:
        V[f"v6-{m}"] = pct(v6[f"{m} N=20"]["success_mean"])
    nine = get(9, "attacks")["data"]
    d9, t9 = nine["data"], nine["tests"]
    attacks = ("flip", "sleeper", "hide", "scare")
    table("attacks", "lcccc", ["Defence", *(a.capitalize() for a in attacks)],
          [[label] + [pct(d9[f"{m} | {a}"]["success_mean"], True) for a in attacks] for m, label in
           {"share": "Believe everything", "trust": "Trust score", "guarded": "Test every rule (guarded)"}.items()])
    for m in ("alone", "honest"):
        V[f"l9-{m}"] = pct(d9[f"{m} | none"]["success_mean"])
    for key, start in {"l9h1": "H1", "l9h2": "H2 · trust", "l9h2late": "H2 · same"}.items():
        t = next(v for k, v in t9.items() if k.startswith(start))
        V[key], V[key + "p"] = diff(t), p(t["p_holm"])
    for term in ("past", "topic", "depth", "recency"):
        word = {"past": "without past", "topic": "without accuracy on this", "depth": "without experience", "recency": "without recency"}[term]
        V[f"abl-{term}"] = diff(next(v for k, v in t9.items() if word in k))
    bw = get(9, "bandwidth")["data"]
    table("bandwidth", "lrr", ["Message", "Bytes", "Relative"],
          [[k.replace(" (ours, JSON)", " (JSON)"), f"{v['mean']:,.0f}", f"{num(bw['ratio'][k])}$\\times$"] for k, v in bw["bytes"].items()])
    V["bw-logzip"] = num(bw["ratio"]["Step-by-step logs, compressed"])
    V["bw-counts"] = num(bw["ratio"]["Table of outcome counts per tile (JSON)"], 2)

    # ── body (Level 10) ──
    ten = get(10, "perfect_shield", False)["data"]["families"]
    table("body", "lcccc", ["Body", *FAMILIES.values()],
          [[label] + [f"{pct(ten[f][b]['timeout'], True)} / {num(ten[f][b]['steps_to_goal'])}" for f in FAMILIES] for b, label in
           {"standard": "Standard", "aware": "Shield-aware", "wall": "Standard, block shown as wall"}.items()])

    # ── memory as attention (Level 11) ──
    path = RESULTS / "level_11" / "tables" / "memory.json"
    if path.exists():
        m11 = json.loads(path.read_text())["data"]
        D = m11["data"]
        cell = lambda g, k, e="fresh": D[f"{e} | {g} | {k}"]                     # noqa: E731
        both = lambda g, k, label: [label, pct(cell(g, k)["success"], True), pct(cell(g, k)["before"]), pct(cell(g, k)["after"]),   # noqa: E731
                                    num(cell(g, k)["life_deaths"]), pct(cell(g, k, "surprise")["success"])]
        recall = {"none": "No memory", "lookup": "Exact lookup", "equal": "Equal weights, top 5", "nearest": "Nearest experience",
                  "attention": "Learned attention", "merged": "Learned attention + merging", "no sim": "\\quad without similarity",
                  "no time": "\\quad without time", "no surprise": "\\quad without surprise", "oracle": "Perfect knowledge"}
        save = {"oldest": "Forget the oldest", "random": "Forget at random", "unsurprising": "Forget the least surprising",
                "unattended": "Forget the least attended", "merged unattended": "Forget the least attended + merging",
                "nearest oldest": "Nearest recall, forget the oldest", "nearest unattended": "Nearest recall, forget the least attended"}
        share = {"nearest alone": "Nearest, alone", "nearest random": "Nearest, shared", "nearest+trust random": "Nearest, distrusted senders ignored",
                 "alone": "Attention, alone", "random": "Attention, shared (random)", "newest": "Attention, shared (newest)",
                 "surprising": "Attention, shared (most surprising)", "attended": "Attention, shared (most attended)",
                 "random, no trust": "Attention without trust, shared", "merged alone": "Attention + merging, alone",
                 "merged random": "Attention + merging, shared (random)", "merged attended": "Attention + merging, shared (most attended)"}
        head = ["Condition", "Success", "Before", "After", "Deaths/life", "Success (orig.)"]
        table("memory", "lccccc", head, [both("recall", k, v) for k, v in recall.items()] + [None] +
              [both("save", k, v) for k, v in save.items()] + [None] + [both("share", k, v) for k, v in share.items()])
        for g, ks in (("recall", recall), ("save", save), ("share", share)):
            for k in ks:
                V[f"m-{g}-{k}"], V[f"m-{g}-{k}-deaths"] = pct(cell(g, k)["success"]), num(cell(g, k)["life_deaths"])
                V[f"o-{g}-{k}"], V[f"o-{g}-{k}-deaths"] = pct(cell(g, k, "surprise")["success"]), num(cell(g, k, "surprise")["life_deaths"])
        for group in ("registered", "exploratory"):
            for i, (k, t) in enumerate(m11[group].items()):
                key = k.split(" · ")[0].lower() + ("" if group == "registered" else "x") if " · " in k and k[0] == "H" else f"x{i}"
                scale = 1 if "deaths" in k else 100
                V[key], V[key + "p"] = diff(t, scale), p(t["p_holm"])

        listen = stats.paired_test(cell("share", "merged random")["success"]["per_seed"], cell("share", "nearest alone")["success"]["per_seed"])
        V["listen"], V["listenp"] = diff(listen), p(listen["p"])
    # ── the full hybrid (Level 12) ──
    twelve = get(12, "hybrid")["data"]
    H = twelve["data"]
    minds = {"memory": "Memory only: attention + trust", "nearest+trust": "Memory only: nearest trusted experience",
             "llm": "LLM only: newest rule$^\\dagger$", "llm+trust": "LLM only: newest trusted rule$^\\dagger$",
             "llm vote": "LLM only: trust-weighted vote$^\\dagger$", "switch": "Simple hybrid: rule, else nearest$^\\dagger$",
             "hybrid random": "Hybrid, LLM reads 2 random memories$^\\dagger$", "hybrid": "Hybrid, LLM reads the 2 most attended$^\\dagger$",
             "hybrid no rule trust": "\\quad without trust in rules$^\\dagger$", "hybrid all": "\\textbf{Hybrid, LLM reads everything}$^\\dagger$",
             "oracle": "Perfect knowledge"}
    alone = lambda m: pct(H[f"alone | {m} | 0.0"]["success"]) if f"alone | {m} | 0.0" in H else "--"                 # noqa: E731
    table("hybrid", "lcccccc", ["NPC", "Success", "Before", "After", "Deaths/life", "Read", "Success, alone"],
          [r for m, label in minds.items() for r in ([None] if m in ("llm", "switch", "oracle") else []) + [
              [label, pct(H[f"village | {m} | 0.0"]["success"], True), pct(H[f"village | {m} | 0.0"]["before"]), pct(H[f"village | {m} | 0.0"]["after"]),
               num(H[f"village | {m} | 0.0"]["life_deaths"]), num(H[f"village | {m} | 0.0"]["reads"], 0), alone(m)]]])
    for k, d in H.items():
        place, m, rate = k.split(" | ")
        key = f"h-{ {'village': 'v', 'alone': 'a'}.get(place, 's') }-{m}" + ("" if rate == "0.0" else f"-{float(rate) * 100:.0f}")
        V[key], V[key + "-deaths"] = pct(d["success"]), num(d["life_deaths"])
        V[key + "-before"], V[key + "-after"], V[key + "-reads"] = pct(d["before"]), pct(d["after"]), num(d["reads"], 0)
    for k, t in twelve["registered"].items():
        key = "j" + k.split(" · ")[0].lower()
        V[key], V[key + "p"] = diff(t), p(t["p_holm"])
    for key, start in {"j-m10": "LLM misreads 10%", "j-m20": "LLM misreads 20%", "j-m30": "LLM misreads 30%", "j-sparse": "hybrid, LLM reads 2 per round − memory",
                       "j-slots": "16 slots", "j-sparse-deaths": "deaths per life: hybrid, LLM reads 2", "j-deaths": "deaths per life: hybrid − memory",
                       "j-deaths-llm": "deaths per life: hybrid − LLM"}.items():
        name, t = next((k, t) for k, t in twelve["exploratory"].items() if k.startswith(start))
        V[key] = diff(t, 1 if "deaths" in name else 100)
    for r, s in twelve["llm_weight"].items():
        V[f"w-{float(r) * 100:.0f}"] = num(s)

    # ── does it hold up? (Level 13) ──
    thirteen = get(13, "robustness")["data"]
    R = thirteen["data"]
    rows13 = {"forget": {"oldest": "Forget the oldest", "random": "Forget at random", "unused": "Forget the least recently used (LRU)",
                         "safe": "Hand-made: forget safe events first", "unsurprising": "Forget the least surprising",
                         "unattended": "\\textbf{Forget the least attended}", "unlimited": "Unlimited memory"},
              "recall": {"knn": "Majority of the 5 nearest", "attention": "Learned attention + merging", "nearest": "Nearest experience"},
              "village": {"memory": "Memory only", "llm+trust": "LLM only: newest trusted rule$^\\dagger$", "llm strikes": "\\quad rules dropped after two failures$^\\dagger$",
                          "switch": "Rules first, else nearest$^\\dagger$", "hybrid": "Hybrid, LLM reads the 2 most attended$^\\dagger$",
                          "hybrid all": "\\textbf{Hybrid, LLM reads everything}$^\\dagger$", "oracle": "Perfect knowledge"}}
    table("robust", "lcccc|cccc", ["", *["Success", "Before", "After", "Deaths/life"] * 2],
          [r for g, ms in rows13.items() for r in ([None] if g != "forget" else []) + [
              [label] + [x for w in "AB" for x in (pct(R[f"{w} | {g} | {m}"]["success"], True), pct(R[f"{w} | {g} | {m}"]["before"]),
                                                   pct(R[f"{w} | {g} | {m}"]["after"]), num(R[f"{w} | {g} | {m}"]["life_deaths"]))] for m, label in ms.items()]])
    for k, d in R.items():
        w, g, m = k.split(" | ")
        V[f"r-{w}-{g}-{m}"], V[f"r-{w}-{g}-{m}-deaths"], V[f"r-{w}-{g}-{m}-after"] = pct(d["success"]), num(d["life_deaths"]), pct(d["after"])
    for k, t in thirteen["registered"].items():
        key = k.split(" · ")[0].lower() + k.split("world ")[1][0]
        deaths = "deaths" in k
        V[key], V[key + "p"] = diff(t, 1 if deaths else 100, 2 if key.startswith("r3") else 1), p(t["p_holm"])

    # ── real, blind models (Level 12, and Level 13 with the main one) ──
    from research.hybrid import Reader
    from research.levels.common import Plan, world
    from research.llm import LLM
    SMALL = {"llama3.1-8b": "Llama 3.1 8B", "qwen2.5-7b": "Qwen 2.5 7B", "llama3.2-3b": "Llama 3.2 3B"}
    # key used in the paper -> name, provider, model; a model appears as soon as its results exist
    SOURCES = {m: (name, "local", m) for m, name in SMALL.items()} | {
        "gpt-oss-120b": ("gpt-oss-120b", "groq", "openai/gpt-oss-120b"),
        "qwen3.8-27b": ("Qwen 3.8 27B", "groq", "qwen/qwen3.8-27b"),
        "gpt-oss-20b": ("gpt-oss-20b", "groq", "openai/gpt-oss-20b"),
        "nemotron": ("Nemotron 3.5 Super", "openrouter", "nvidia/nemotron-3.5-super-vl:free")}
    REAL = {m: name for m, (name, *_) in SOURCES.items()}
    file = lambda level, name, m: RESULTS / f"level_{level}" / "tables" / f"{name}.{Plan(provider=SOURCES[m][1], model=SOURCES[m][2]).tag}.json"   # noqa: E731
    real = {m: json.loads(file(12, "hybrid", m).read_text())["data"] for m in REAL if file(12, "hybrid", m).exists()}
    share = lambda x: f"{x * 100:.0f}"                                                                               # noqa: E731
    rows = []
    for m, r in real.items():
        T = r["registered"]
        find = lambda start: next(t for k, t in T.items() if k.startswith(start))                                    # noqa: E731
        # the answers come from the committed cache: no model is needed here
        q, D12 = r["reading"] | Reader.ask(LLM(*SOURCES[m][1:]), world("surprise", 0, Plan())).precision(), r["data"]
        rows.append([REAL[m], share(q["wrong"]), share(q["missed"]), share(q["precision"]), num(r["llm_weight"]["0.0"]),
                     pct(D12["village | memory | 0.0"]["success"]), pct(D12["village | llm+trust | 0.0"]["success"]),
                     pct(D12["village | hybrid all | 0.0"]["success"]), diff(find("H1")), diff(find("H2a"))])
        for k, d in D12.items():
            place, mind, _ = k.split(" | ")
            V[f"{m}-{place[0] if place != 'village, 16 slots' else 's'}-{mind}"] = pct(d["success"])
            V[f"{m}-{place[0] if place != 'village, 16 slots' else 's'}-{mind}-deaths"] = num(d["life_deaths"])
        for k, v in q.items():
            V[f"{m}-{k}"] = share(v)
        V[f"{m}-gain"] = f"{find('H1')['diff'] * 100:.1f}"
        V[f"{m}-weight"] = num(r["llm_weight"]["0.0"])
        for h in ("H1", "H2a", "H2b", "H3", "H6", "H7", "H8"):
            V[f"{m}-{h.lower()}"], V[f"{m}-{h.lower()}p"], V[f"{m}-{h.lower()}raw"] = diff(find(h)), p(find(h)["p_holm"]), p(find(h)["p"])
        V[f"{m}-dead"] = diff(next(t for k, t in r["exploratory"].items() if k.startswith("deaths per life: hybrid − memory")), 1)
        V[f"{m}-dead2"] = diff(next(t for k, t in r["exploratory"].items() if k.startswith("deaths per life: hybrid, LLM reads 2")), 1)
    sim = [["\\quad simulated, " + f"{float(x) * 100:.0f}\\% wrong", share(float(x)), "--", "--", num(twelve["llm_weight"][x]), pct(H["village | memory | 0.0"]["success"]),
            pct(H[f"village | llm+trust | {x}"]["success"]), pct(H[f"village | hybrid all | {x}"]["success"]), V[f"j-m{float(x) * 100:.0f}"], "--"] for x in ("0.1", "0.2", "0.3")]
    if real:
        table("real", "lcccccccll", ["Reader", "wrong", "missed", "precision", "$w_{\\text{mean}}$", "Memory", "LLM only", "\\textbf{Hybrid}",
                                     "Hybrid $-$ memory", "Hybrid $-$ LLM only"], rows + [None] + sim)
        gains(twelve, {REAL[m]: r for m, r in real.items()}, get(14, "literature")["data"])
        both_p = {k: next(t for n, t in real["llama3.1-8b"]["registered"].items() if n.startswith(k))["p"] for k in ("H1", "H2a")}
        lo, hi = sorted(both_p, key=both_p.get)
        V[f"real-{lo.lower()}p"] = p(2 * both_p[lo])
        V[f"real-{hi.lower()}p"] = p(max(2 * both_p[lo], both_p[hi]))
    et = get(12, "error_types")["data"]
    for k, d in et["data"].items():
        kind, wrong = k.split(" | ")
        for mind in ("hybrid all", "llm+trust"):
            V[f"e-{kind}-{float(wrong) * 100:.0f}-{mind}"] = pct(d[mind]["success"])
    for h in ("M1", "M2"):
        t = next(t for k, t in et["registered"].items() if k.startswith(h))
        V[h.lower()], V[h.lower() + "p"] = diff(t), p(t["p_holm"])
    for short, m in (("r8", "llama3.1-8b"), ("r120", "gpt-oss-120b")):          # Level 13 with real models
        path = file(13, "robustness", m)
        if not path.exists():
            continue
        r13 = json.loads(path.read_text())["data"]
        for w in "AB":
            for mind in ("memory", "llm+trust", "llm strikes", "switch", "hybrid", "hybrid all"):
                d = r13["data"][f"{w} | village | {mind}"]
                V[f"{short}-{w}-{mind}"], V[f"{short}-{w}-{mind}-deaths"] = pct(d["success"]), num(d["life_deaths"])
            for h in ("R5", "R6", "R7"):
                t = next(t for k, t in r13["registered"].items() if k.startswith(h) and f"world {w}" in k)
                V[f"{short}-{h.lower()}{w}"], V[f"{short}-{h.lower()}{w}p"] = diff(t), p(t["p_holm"])
            V[f"{short}-gain{w}"] = f"{next(t for k, t in r13['registered'].items() if k.startswith('R5') and f'world {w}' in k)['diff'] * 100:.1f}"
            V[f"{short}-dead{w}"] = diff(next(t for k, t in r13["exploratory"].items() if k == f"world {w}, deaths per life: hybrid − memory only"), 1)

    # ── predictions about the larger models, and how they read surprising events ──
    large = json.loads((RESULTS / "level_12" / "tables" / "large_models.json").read_text())
    for k, t in large["tests"].items():
        key = k.split(" · ")[0].lower() + (re.search(r"room ([AB])", k)[1] if "room" in k else "")
        V[key], V[key + "p"] = diff(t), p(t["p_holm"])
    for t in large.get("exploratory", {}).values():
        V["twin"], V["twinp"] = diff(t), p(t["p"])
    for m, (name, *_) in SOURCES.items():
        if name in large["curve"]:
            V[f"{m}-curve"], V[f"{m}-off"] = (f"{large['curve'][name][x] * 100:.1f}" for x in ("predicted", "off"))
    for name, r in json.loads((RESULTS / "level_12" / "tables" / "surprise_reading.json").read_text()).items():
        for kind in r:
            V[f"sr-{name}-{kind}"] = share(r[kind]["missed"])

    # ── rivals and objections from the literature (Level 14) ──
    lit = get(14, "literature")["data"]
    for k, d in lit["data"].items():
        if k.startswith("village"):
            _, kind, rate = k.split(" | ")
            for mind in ("llm+trust", "hybrid all"):
                if mind in d:
                    V[f"{kind[:3]}-{float(rate) * 100:.0f}-{mind}"] = pct(d[mind]["success"])
        else:
            w, m = k.split(" | ")
            V[f"n-{w}-{m}"], V[f"n-{w}-{m}-deaths"], V[f"n-{w}-{m}-after"] = pct(d["success"]), num(d["life_deaths"]), pct(d["after"])
    for k, t in lit["registered"].items():
        key = k.split(" · ")[0].lower() + (re.search(r"world ([AB])", k)[1] if "world" in k else "")
        V[key], V[key + "p"] = diff(t, 1 if "deaths" in k else 100), p(t["p_holm"])
    for k, t in lit["exploratory"].items():
        if k.endswith("hybrid − memory only"):
            V[f"g-{k.split('%')[0]}-{k.split()[1][:3]}"] = diff(t)
    rival = get(14, "rival_gate", llm=False)["data"]
    for k, d in rival["data"].items():
        w, m = k.split(" | ")
        V[f"n-{w}-{m}"], V[f"n-{w}-{m}-deaths"], V[f"n-{w}-{m}-after"] = pct(d["success"]), num(d["life_deaths"]), pct(d["after"])
    for k, t in rival["registered"].items():
        w = re.search(r"world ([AB])", k)[1]
        V["p1" + w], V["p1" + w + "p"] = diff(t, 1), p(t["p_holm"])
    fixed = json.loads((HERE.parent / "results/level_14/tables/fixed_weight.local.json").read_text())["data"]
    V["fixed-weight"] = num(fixed["data"]["fixed weight"])
    for i, m in enumerate(SMALL, 1):
        t = next(t for k, t in fixed["registered"].items() if k.startswith(f"W{i} "))
        V[f"w{i}"], V[f"w{i}p"] = diff(t), p(t["p_holm"])
        V[f"w{i}d"] = diff(next(t for k, t in fixed["exploratory"].items() if k.startswith(REAL[m] + ",")), 1)
        V[f"{m}-learned"], V[f"{m}-fixed"] = pct(fixed["data"][m]["learned"]["success"]), pct(fixed["data"][m]["fixed"]["success"])

    # ── compact tables for the workshop version (paper/short) ──
    short = {"oldest": "Oldest", "random": "Random", "unused": "Least recently used", "unsurprising": "Least surprising",
             "unattended": "\\textbf{Least attended}", "safe": "Safe events first (hand-made)", "unlimited": "None (unlimited)"}
    ci = lambda x, k=1: f"{x['mean'] * k:.1f} {{\\tiny[{x['ci95'][0] * k:.0f}, {x['ci95'][1] * k:.0f}]}}"                 # noqa: E731
    table("short_forget", "lcccc", ["", "\\multicolumn{2}{c}{$7{\\times}7$ room}", "\\multicolumn{2}{c}{$8{\\times}8$ room} \\\\ Forget & deaths & after & deaths & after"],
          [[label] + [x for w in "AB" for x in (ci(R[f"{w} | forget | {m}"]["life_deaths"]), pct(R[f"{w} | forget | {m}"]["after"]))] for m, label in short.items()] +
          [["TokenWorth, rebuilt"] + [x for w in "AB" for x in (ci(rival["data"][f"{w} | gate"]["life_deaths"]), pct(rival["data"][f"{w} | gate"]["after"]))]])
    if real:
        table("short_real", "lcccccc", ["Reader", "wrong", "$w_{\\text{mean}}$", "rules only", "\\textbf{hybrid}", "\\multicolumn{2}{c}{hybrid $-$ memory}"],
              [[REAL[m], share(r["reading"]["wrong"]), num(r["llm_weight"]["0.0"]), pct(r["data"]["village | llm+trust | 0.0"]["success"]),
                pct(r["data"]["village | hybrid all | 0.0"]["success"]), *V[f"{m}-h1"].replace(" [", "|[", 1).split("|")] for m, r in real.items()] +
              [None, ["Ideal$^\\dagger$", "0", num(twelve["llm_weight"]["0.0"]), V["h-v-llm+trust"], V["h-v-hybrid all"], *V["jh1"].replace(" [", "|[", 1).split("|")]])

    V["llm"] = {"claude-manual": "Claude (answers written by hand)"}.get(tag, tag)
    macros = ["% generated by build_tables.py", "\\makeatletter",
              "\\newcommand{\\V}[1]{\\@ifundefined{v@#1}{\\PackageError{paper}{No value for #1}{}}{\\@nameuse{v@#1}}}"]
    macros += [f"\\@namedef{{v@{k}}}{{{v}}}" for k, v in V.items()]
    (OUT / "values.tex").write_text("\n".join(macros + ["\\makeatother"]) + "\n")
    figs = {"baselines": (7, "baselines", True), "budget": (7, "experience_budget", True), "tests": (8, "cheaper_tests", True),
            "memory": (11, "memory", False), "hybrid": (12, "hybrid", True), "robust": (13, "robustness", True)}
    for name, (level, stem, llm) in figs.items():
        src = RESULTS / f"level_{level}" / "figures" / (f"{stem}.{tag}.png" if llm else f"{stem}.png")
        if src.exists():
            shutil.copy(src, OUT / f"fig_{name}.png")
    print(f"{len(V)} values, tables: {', '.join(sorted(q.stem for q in OUT.glob('*.tex')))}")


if __name__ == "__main__":
    main()
