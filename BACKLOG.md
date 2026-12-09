---
kind: backlog
date: 2026-12-09
---

# Pletka ontologies — Backlog

The open work on this repository: modules to fix, versions to publish and
tooling to build. This file is the source of truth; update an item's status
in the same commit as the work. `CLAUDE.md` says how to fix a module and
publish a version.

Status: `[~]` in progress · `[ ]` not started · `[?]` needs a decision first ·
`[-]` deferred · `[x]` done (kept until the next sweep).

Last swept: 2026-12-09.

---

## Now

- `[ ]` **Rebuild the other OntoME modules with the tool.** Seven more modules
  come from OntoME exports: `aaao`, `admo`, `cpro`, `globo`, `mahero`, `pwro`
  and `crmaaa`. They were imported by hand from the older export format and
  may carry the same defects as the old SDHSS files: terms of two OntoME
  namespaces merged under one IRI, bare-code references that match nothing,
  labels that disagree with their IRIs. First compare each against its
  current OntoME export. Then extend `tools/ontome_sdh.py` into a general
  `tools/ontome.py`, configured per module (OntoME namespace id, our
  namespace, IRI form), and rebuild the ones that differ. Keep the IRIs
  projects already use; check them on a project that uses the module before
  publishing. _→ `CLAUDE.md` "SDHSS: rebuilding from OntoME"._

- `[ ]` **aaao: the source says 2.0, the module is 2.2.** `aaao/src` states
  "Art and Architectural Argumentation Ontology Version 2.0", but the module
  is published as `aaao 2.2`. Find out which OntoME version the file really
  is, and say so in the README. Never retag a published version; a
  correction is a new version. Do this together with the item above.

- `[ ]` **Check every module against crm 7.1.3, not only the ones projects
  flagged.** The `-crm7` versions fixed the extensions that the 63 migrated
  projects reported as `ontology-incompatible`. Modules no project combined
  with crm 7.1.3 were never checked: `frbroo`, `edm`, `la-addons`,
  `crmsurv`, `crmaaa`, `mahero`, `globo`, `hdt`, `spec`, `so` and others.
  Make a scratch project per module that requires it with crm 7.1.3, run
  `pletka check`, and fix what fails by the CRM 7 rules. An extension that
  requires crm 6.2 on purpose (`frbroo`) stays as it is; write that down
  here.

## Next

- `[?]` **crmsci 1.2.6 or 2.0 in projects.** crmsci 1.2.6's namespace
  (`http://www.cidoc-crm.org/cidoc-crm/CRMsci/`) lies inside crm's, so with
  1.2.6 selected, terms the other extensions take from crmsci 2.0 were
  counted as missing crm terms. The `-crm7` versions of crmarchaeo and
  crmtex avoid this by requiring crmsci 2.0, but projects still select
  1.2.6. Decide whether to recommend crmsci 2.0 for every project on crm
  7.1.3 (and mark 1.2.6 retracted for that use), or to keep both.

- `[ ]` **Report the SDHSS label defect to OntoME.** In SDHSS Core v1.2
  (OntoME namespace 365), property P56 has only one label, "belongs to",
  tagged `fr` although it is English. `tools/ontome_sdh.py` reports it and
  uses it. Ask the SDHSS maintainers to tag it `en` (and add the French).

- `[ ]` **Report OntoME's export defects.** The RDFS export
  (`namespaces-rdfs.rdf`) writes `rdfs:Property` instead of `rdf:Property`
  and `rdf:ressource` instead of `rdf:resource` on every domain and range.
  `withInverseProperties=0` still includes the inverses. Report these to the
  OntoME team; the tool works around all three, so nothing waits on it.

## Later

- `[-]` **A module for the SDHSS CIDOC CRM supplement (OntoME 364).** Not
  published, because no project uses its terms. `tools/ontome_sdh.py` maps
  the few references to it onto their nearest CRM superclass. Publish it
  when a project needs its classes, such as Person Type or Group Type.

- `[-]` **One project on crm 6.2.** One migrated project pins crm 6.2 while
  its extensions are built for crm 7.1.3, which leaves 22
  `ontology-incompatible` errors. That choice belongs to the project, not
  this repository. Nothing to do here unless the project stays on 6.2 and
  needs 6.2-compatible extension versions.

## Done

- `[x]` **`-crm7` versions of the extensions that named CRM 6 terms**
  (2026-12-09): crmdig 3.2.1, crmgeo 1.2.1, crmpe 3.1.3, rdo 1.0, crminf
  0.7, crmarchaeo 2.1.1, crmtex 2.0 and dln 2.0, with namespaces 5 for
  dln's own addresses.
- `[x]` **SDHSS rebuilt from OntoME** (2026-12-09): sdh 1.2 and sdhso
  1.0-ontome, built by `tools/ontome_sdh.py`.
- `[x]` **`CLAUDE.md`** (2026-12-09): the rules and procedures for fixes and
  new versions.
