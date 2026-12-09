"""Build the sdh and sdhso sources from OntoME. Run from the repository root:

  python3 -I tools/ontome_sdh.py . <core ns> <social-life ns> <crm-supplement ns> <out dir>

for example `python3 -I tools/ontome_sdh.py . 365 366 364 /tmp/sdh`: SDHSS Core v1.2, Social Life Core
v1.0 and the SDHSS CIDOC CRM supplement. Each OntoME namespace version has its own id, so a new
SDHSS release is a rerun with its ids. The script downloads
https://ontome.net/api/namespaces-rdfs.rdf?namespace=<id>&withSpecificUri=1 into <out dir> and writes
SDH_ontome<core ns>.rdf and SDHSO_ontome<social-life ns>.rdf there; the same exports give the same
bytes.

What it does to the exports (they are not usable as they come):
- IRIs keep the form the earlier OntoME export gave and projects use:
  https://sdhss.org/ontology/core/1.0/<code>_<English label> (social-life/1.0/ for Social Life).
- Only each module's own terms are written. Inverse properties (P<n>i) and the export's
  declarations of CRM and supplement terms are left out, as in the earlier sources.
- OntoME writes properties as rdfs:Property and domain and range as rdf:ressource; they are read
  as rdf:Property and rdf:resource.
- References are resolved against the clone's crm 7.1.3 and crmsci 2.0. A CRM term 7.1.3 does
  not define becomes its nearest crm 6.2 ancestor that 7.1.3 keeps, a CRM supplement class its
  nearest CRM superclass, and the supplement's P2 (has type) crm P2_has_type.
  CRM 6 primitive values (E59-E62), which 7.1.3 models as literals, become rdfs:Literal.
- A term without an English label takes its first label, reported.
Anything still unresolved stops the build.
"""
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET  # trusted-enough input: Python's parser loads no external entities
from xml.sax.saxutils import escape

R = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
S = "{http://www.w3.org/2000/01/rdf-schema#}"
LANG = "{http://www.w3.org/XML/1998/namespace}lang"
CRM = "http://www.cidoc-crm.org/cidoc-crm/"
SCI = "http://www.cidoc-crm.org/extensions/crmsci/"
LITERAL = "http://www.w3.org/2000/01/rdf-schema#Literal"
CORE, CORE_OUT = "https://sdhss.org/ontology/core/", "https://sdhss.org/ontology/core/1.0/"
SL, SL_OUT = "https://sdhss.org/ontology/social-life-core/", "https://sdhss.org/ontology/social-life/1.0/"
SUP = "https://sdhss.org/ontology/crm-supplement/"
LINKS = ("subClassOf", "subPropertyOf", "domain", "range")
PRIMITIVE = {"E59", "E60", "E61", "E62"}


def download(ns, out):
    path = f"{out}/ontome-{ns}.rdf"
    url = f"https://ontome.net/api/namespaces-rdfs.rdf?namespace={ns}&withSpecificUri=1"
    with urllib.request.urlopen(url, timeout=120) as r:
        open(path, "wb").write(r.read())
    return path


def at_tag(clone, tag, path):
    return subprocess.run(["git", "-C", clone, "show", f"{tag}:{path}"], capture_output=True, text=True, check=True).stdout


def names(text):
    """The local names an RDF file declares (relative or absolute rdf:about)."""
    return {a.rsplit("/", 1)[-1] for a in re.findall(r'rdf:about="([^"]+)"', text)}


def parents_of(text):
    """{local name: [local names of its superclasses and superproperties]}."""
    out = {}
    for e in ET.fromstring(text.lstrip("﻿").encode()):
        a = (e.get(R + "about") or "").rsplit("/", 1)[-1]
        if a:
            out[a] = [(c.get(R + "resource") or "").rsplit("/", 1)[-1] for c in e if c.tag in (S + "subClassOf", S + "subPropertyOf")]
    return out


def terms(path, base):
    """{code: element} of the export's own classes and properties, inverses left out."""
    out = {}
    for e in ET.parse(path).getroot():
        about = e.get(R + "about") or ""
        if about.startswith(base) and e.tag in (S + "Class", R + "Property", S + "Property"):  # OntoME writes rdfs:Property
            code = about[len(base):]
            if not re.fullmatch(r"P\d+i", code):
                out[code] = e
    return out


def english(e):
    """The English label; else the first label, reported (OntoME's core P56 has 'belongs to' tagged fr)."""
    labels = [c for c in e.findall(S + "label") if c.text and c.text.strip()]
    en = [c for c in labels if c.get(LANG) == "en"]
    if not en:
        print(f"no English label: {e.get(R + 'about')}, using {labels[0].text.strip()!r} ({labels[0].get(LANG)})")
    return (en or labels)[0].text.strip()


def slug(label):
    """'Occupation (Temporal entity)' -> 'Occupation_Temporal_entity', "Actor's" -> 'Actors'."""
    return re.sub(r"\s+", "_", re.sub(r"[^A-Za-z0-9 _-]", "", label).strip())


def version(path):
    m = re.search(r"<!--Exported from OntoME-->\s*<!--(.+?)-->", open(path).read())  # the RDFS export's second comment
    return m.group(1).strip() if m else "unknown version"


def write(src, base, iris, resolve, path):
    own = terms(src, base)
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:rdfs="http://www.w3.org/2000/01/rdf-schema#" '
             'xmlns:skos="http://www.w3.org/2004/02/skos/core#">',
             f"  <!-- {escape(version(src))}, from OntoME. Built by pletka-io/ontologies tools/ontome_sdh.py: IRIs "
             "<namespace>/1.0/<code>_<English label>, own terms only, references resolved against crm 7.1.3. -->"]
    for code in sorted(own, key=lambda c: (c[0], int(c[1:]))):
        e = own[code]
        kind = "rdfs:Class" if e.tag == S + "Class" else "rdf:Property"
        lines += [f'  <{kind} rdf:about="{iris[base + code]}">',
                  f'    <skos:notation rdf:datatype="http://www.w3.org/2001/XMLSchema#string">{code}</skos:notation>']
        for c in e.findall(S + "label") + e.findall(S + "comment"):
            if c.text and c.text.strip():
                tag, lang = "rdfs:" + c.tag.split("}")[1], f' xml:lang="{c.get(LANG)}"' if c.get(LANG) else ""
                text = re.sub(r"\r\n?", "\n", c.text.strip())  # OntoME writes &#xD;; git would store the file without it
                lines.append(f"    <{tag}{lang}>{escape(text)}</{tag}>")
        seen = set()
        for c in e:
            name, ref = c.tag.split("}")[1], c.get(R + "resource") or c.get(R + "ressource")
            if name in LINKS and ref and (name, resolve(ref)) not in seen:
                seen.add((name, resolve(ref)))
                lines.append(f'    <rdfs:{name} rdf:resource="{resolve(ref)}"/>')
        lines.append(f"  </{kind}>")
    open(path, "w").write("\n".join(lines + ["</rdf:RDF>"]) + "\n")


def main(clone, core_ns, sl_ns, sup_ns, out):
    core_src, sl_src, sup_src = (download(n, out) for n in (core_ns, sl_ns, sup_ns))
    keep = names(at_tag(clone, "crm/v7.1.3", "crm/src/CIDOC_CRM_v7.1.3.rdfs"))
    sci = names(at_tag(clone, "crmsci/v2.0", "crmsci/src/CRMsci_v2.rdf"))
    parents = parents_of(at_tag(clone, "crm/v6.2", "crm/src/" + re.search(
        r"primary: src/(\S+)", at_tag(clone, "crm/v6.2", "crm/ontology.yaml")).group(1)))
    # the exports name some CRM terms by code only: 7.1.3's name first (E24 was renamed), else 6.2's
    by_code = {n.split("_")[0]: n for n in parents} | {n.split("_")[0]: n for n in keep}
    supplement = {code: [c.get(R + "resource") for c in e.findall(S + "subClassOf") + e.findall(S + "subPropertyOf")]
                  for code, e in terms(sup_src, SUP).items()}
    iris = {}
    for src, base, out_base in ((core_src, CORE, CORE_OUT), (sl_src, SL, SL_OUT)):
        for code, e in terms(src, base).items():
            iris[base + code] = out_base + code + "_" + slug(english(e))
    unresolved, mapped = set(), {}

    def crm(name):
        """A crm 7.1.3 IRI for a crm term name or bare code, via 6.2 ancestors; None if none."""
        if name.split("_")[0] in PRIMITIVE:
            return LITERAL
        todo, seen = [by_code.get(name, name) if "_" not in name else name], set()
        while todo:
            n = todo.pop(0)
            if n in keep:
                return CRM + n
            if n not in seen:
                seen.add(n)
                todo += parents.get(n, [])
        return None

    def resolve(ref):
        to = None
        if ref in iris:
            return iris[ref]
        if ref == SUP + "P2":
            to = CRM + "P2_has_type"
        elif ref.startswith(SUP):
            for up in supplement.get(ref[len(SUP):], []):
                to = to or resolve(up)
        elif ref.startswith(SCI):
            to = ref if ref[len(SCI):] in sci else None
        elif ref.startswith(CRM):
            to = crm(ref[len(CRM):])
        if to is None:
            unresolved.add(ref)
            return ref
        if to != ref:
            mapped[ref] = to
        return to

    write(core_src, CORE, iris, resolve, f"{out}/SDH_ontome{core_ns}.rdf")
    write(sl_src, SL, iris, resolve, f"{out}/SDHSO_ontome{sl_ns}.rdf")
    for ref, to in sorted(mapped.items()):
        if not re.fullmatch(re.escape(CRM) + r"[EP]\d+i?", ref) or not to.startswith(ref + "_"):  # a bare code named in full is no news
            print(f"mapped {ref} -> {to}")
    if unresolved:
        sys.exit("unresolved: " + ", ".join(sorted(unresolved)))


if __name__ == "__main__":
    main(*sys.argv[1:])
