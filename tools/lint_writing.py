"""Check WHITEPAPER.tex against the writing rules in .claude/CLAUDE.md.

Reports, per paragraph of prose: sentences over 25 words, paragraphs over
150 words or 6 sentences (the abstract, one paragraph by IEEE convention, is
exempt from this one), more than one "which", banned words and phrases,
colons and em-dashes in sentences, section references, and three sentences
in a row within 3 words of each other in length.
"""
import re
import sys

BANNED = (
    "delve leverage utilize utilise facilitate underscore foster harness streamline "
    "endeavor spearhead embark illuminate transcend bolster cultivate elevate unpack "
    "orchestrate crucial pivotal transformative groundbreaking seamless robust intricate "
    "nuanced multifaceted comprehensive invaluable poignant enduring vibrant meticulous "
    "bespoke paramount overarching holistic tapestry testament landscape realm paradigm "
    "synergy interplay journey beacon catalyst cornerstone linchpin substrate moreover "
    "furthermore consequently nevertheless nonetheless subsequently notably arguably "
    "essentially fundamentally ultimately basically actually very"
).split()
BANNED_PHRASES = [
    "when it comes to", "serves as a reminder", "at the end of the day", "in conclusion",
    "to summarize", "not only", "in order to", "due to the fact", "it is important to note",
    "plays a key role", "sheds light", "paves the way", "load-bearing", "blast radius",
]
LOCKED_WRONG = ["private send", "private tx", "utxo", "confidential transfer", "key image",
                "gas price", "priority fee", "view key", "multi-send"]


def strip_latex(text: str) -> str:
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\\\\[[^\]]*\]", " ", text)
    text = re.sub(r"\\(ref|eqref)\{[^}]*\}", "N", text)
    text = text.replace("assumeutxo", "assume-snapshot")
    for env in ("figure\\*", "figure", "tikzpicture", "equation", "equation\\*", "align\\*",
                "multline\\*", "table\\*", "table", "tabular"):
        text = re.sub(r"\\begin\{%s\}.*?\\end\{%s\}" % (env, env), " ", text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", " EQ ", text, flags=re.S)
    text = re.sub(r"\\cite\{[^}]*\}", "", text)
    text = re.sub(r"\\label\{[^}]*\}", "", text)
    text = re.sub(r"\$[^$]*\$", "X", text)
    text = re.sub(r"\\(textbf|texttt|emph|IEEEPARstart)\{([^}]*)\}(\{([^}]*)\})?",
                  lambda m: m.group(2) + (m.group(4) or ""), text)
    text = re.sub(r"\\(begin|end)\{[^}]*\}", "\n\n", text)
    text = re.sub(r"\\item", "\n\n", text)
    text = text.replace("~", " ").replace("\\%", "%").replace("``", '"').replace("''", '"')
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = text.replace("{", "").replace("}", "")
    return text


def sentences(par: str):
    par = re.sub(r"\b(e\.g|i\.e|et al|Sec|Fig|vs)\.", lambda m: m.group(0).replace(".", ""), par)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", par.strip())
    return [p for p in parts if p.strip()]


def main(path: str) -> int:
    raw = open(path, encoding="utf-8").read()
    body = raw.split("\\begin{abstract}", 1)[1].split("\\bibliographystyle", 1)[0]
    # Section references in the source.
    problems = []
    for m in re.finditer(r"(Section|Sec\.)~?\\ref\{sec:", body):
        problems.append(f"section reference: {body[m.start():m.start()+40]!r}")
    # Headings are exempt from sentence rules: drop them.
    body = re.sub(r"\\(sub)*section\*?\{[^}]*\}", "\n\n", body)
    body = re.sub(r"\\caption\{[^}]*\}", "", body)
    # The abstract is one paragraph (IEEE), so it is exempt from the
    # paragraph-length rule; every other check still applies to it.
    abstract_src, rest = body.split("\\end{abstract}", 1)
    split = lambda t: [p.strip() for p in re.split(r"\n\s*\n", strip_latex(t)) if len(p.split()) > 3]
    abstract_pars = split(abstract_src)
    pars = [(p, True) for p in abstract_pars] + [(p, False) for p in split(rest)]
    for par, in_abstract in pars:
        flat = " ".join(par.split())
        sents = sentences(flat)
        words = len(flat.split())
        head = flat[:60]
        if in_abstract and len(abstract_pars) > 1:
            problems.append(f"abstract must be one paragraph: {head!r}")
        if not in_abstract and (words > 150 or len(sents) > 6):
            problems.append(f"long paragraph ({words} words, {len(sents)} sentences): {head!r}")
        if len(re.findall(r"\bwhich\b", flat, re.I)) > 1:
            problems.append(f"'which' more than once: {head!r}")
        lens = [len(s.split()) for s in sents]
        for s, n in zip(sents, lens):
            if n > 25:
                problems.append(f"sentence {n} words: {s[:90]!r}")
            body_s = re.sub(r"^[A-Z][^.]*?\.\s", "", s) if s.startswith(tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ")) else s
            if ":" in s and "http" not in s:
                problems.append(f"colon: {s[:90]!r}")
            if "---" in s or "\u2014" in s:
                problems.append(f"em-dash: {s[:90]!r}")
        for i in range(len(lens) - 2):
            w = lens[i:i + 3]
            if max(w) - min(w) <= 3:
                problems.append(f"rhythm {w}: {sents[i][:60]!r}")
        low = flat.lower()
        for w in BANNED:
            if re.search(r"\b%s\b" % w, low):
                problems.append(f"banned word '{w}': {head!r}")
        for ph in BANNED_PHRASES + LOCKED_WRONG:
            if ph in low:
                problems.append(f"banned phrase '{ph}': {head!r}")
        if re.search(r"\bit is not\b|\bis not just\b", low):
            problems.append(f"'it is not X' construction?: {head!r}")
    for p in problems:
        print(p)
    print(f"-- {len(problems)} findings in {len(pars)} paragraphs")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
