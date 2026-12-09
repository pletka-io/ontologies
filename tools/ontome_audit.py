"""Compare a published module with an OntoME version. Run from the repository root:

  python3 -I tools/ontome_audit.py . <module>@<tag> <OntoME namespace id> <cache dir>

for example `python3 -I tools/ontome_audit.py . aaao@aaao/v2.2 430 /tmp/ontome`. It reports IRIs
declared twice with different labels, references into the module's namespace that it does not
declare, codes only one side has (our files keep inverse properties, `…i`), and labels that
differ. Find the namespace id of an OntoME version on its page at https://ontome.net/namespace.
"""
import collections, re, subprocess, sys, urllib.request, os
import xml.etree.ElementTree as ET  # Python's parser loads no external entities

R = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
S = "{http://www.w3.org/2000/01/rdf-schema#}"
O = "{http://www.w3.org/2002/07/owl#}"
LANG = "{http://www.w3.org/XML/1998/namespace}lang"
KINDS = {S + "Class", O + "Class", R + "Property", S + "Property", O + "ObjectProperty", O + "DatatypeProperty"}


def en(e):
    ls = [l for l in e.findall(S + "label") if l.text and l.text.strip()]
    x = [l for l in ls if l.get(LANG) == "en"] or ls
    return x[0].text.strip() if x else None


def terms(root, base):
    """{iri: [(code, label)]} of declarations under base (an IRI can be declared twice)."""
    out = collections.defaultdict(list)
    xml_base = root.get("{http://www.w3.org/XML/1998/namespace}base") or base
    for e in root.iter():
        if e.tag not in KINDS:
            continue
        a = e.get(R + "about") or ""
        if a and not re.match(r"[a-z]+:", a):  # relative to xml:base (admo)
            a = xml_base + a
        if a.startswith(base) and a != base:
            local = a[len(base):]
            out[a].append((re.match(r"[A-Za-z]*\d+i?", local).group(0) if re.match(r"[A-Za-z]*\d+i?", local) else local, en(e)))
    return out


def refs(root, base):
    return {(c.get(R + "resource") or c.get(R + "ressource")) for c in root.iter()
            if (c.get(R + "resource") or c.get(R + "ressource") or "").startswith(base)}


def main(clone, modref, ns, cache):
    mod, ref = modref.split("@")
    yaml = subprocess.run(["git", "-C", clone, "show", f"{ref}:{mod}/ontology.yaml"], capture_output=True, text=True, check=True).stdout
    base = re.search(r"^  namespace: (\S+)", yaml, re.M).group(1)
    src = re.search(r"primary: (\S+)", yaml).group(1)
    ours = ET.fromstring(subprocess.run(["git", "-C", clone, "show", f"{ref}:{mod}/{src}"], capture_output=True, check=True).stdout)
    path = f"{cache}/ontome-{ns}.rdf"
    if not os.path.exists(path):
        with urllib.request.urlopen(f"https://ontome.net/api/namespaces-rdfs.rdf?namespace={ns}&withSpecificUri=1", timeout=120) as r:
            open(path, "wb").write(r.read())
    exp_root = ET.parse(path).getroot()
    exp_base = exp_root.get("{http://www.w3.org/XML/1998/namespace}base") or ""
    version = re.search(r"<!--Exported from OntoME-->\s*<!--(.+?)-->", open(path).read())
    t_ours, t_exp = terms(ours, base), terms(exp_root, exp_base)
    print(f"== {mod}@{ref} ({base}) vs OntoME {ns} {version.group(1) if version else ''} ({exp_base})")
    dup = {a: v for a, v in t_ours.items() if len({l for _, l in v}) > 1}
    print(f"ours: {len(t_ours)} IRIs; export: {len(t_exp)} terms (inverses incl.)")
    print(f"merged IRIs (one IRI, two labels): {len(dup)}", [a[len(base):] for a in list(dup)[:8]])
    dangling = sorted(r for r in refs(ours, base) if r not in t_ours)
    print(f"dangling own references: {len(dangling)}", [d[len(base):] for d in dangling[:8]])
    code_ours = collections.defaultdict(set)
    for a, v in t_ours.items():
        for c, l in v:
            code_ours[c].add(l)
    code_exp = {}
    for a, v in t_exp.items():
        c, l = v[0]
        if not re.fullmatch(r"[A-Za-z]*\d+i", c):
            code_exp[c] = l
    only_ours = sorted(set(code_ours) - set(code_exp), key=lambda c: (re.sub(r"\d", "", c), int(re.sub(r"\D", "", c) or 0)))
    only_exp = sorted(set(code_exp) - set(code_ours), key=lambda c: (re.sub(r"\d", "", c), int(re.sub(r"\D", "", c) or 0)))
    diff = [c for c in code_ours if c in code_exp and code_exp[c] not in code_ours[c]]
    print(f"codes only ours: {len(only_ours)}", only_ours[:12])
    print(f"codes only in export: {len(only_exp)}", only_exp[:12])
    print(f"label differs: {len(diff)}", [(c, sorted(code_ours[c])[0], code_exp[c]) for c in diff[:5]])
    sample = list(t_ours)[:2]
    print("our IRI form:", [s[len(base):] for s in sample])


if __name__ == "__main__":
    main(*sys.argv[1:])
