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

- `[ ]` **A general OntoME tool for new upstream versions.** The audit below
  found nothing to repair, but newer OntoME versions exist (aaao 2.3.2 is
  OntoME 430). Generalise `tools/ontome_sdh.py` into `tools/ontome.py`,
  configured per module: OntoME namespace id, our namespace, and whether the
  module keeps inverse properties. aaao, crmaaa, cpro, globo, pwro and
  mahero keep them (`ZP1i_…`) and projects may use them; SDHSS drops them.
  A rebuild of a published version must reproduce its terms, which
  `tools/ontome_audit.py` checks. _→ `CLAUDE.md` "SDHSS: rebuilding from
  OntoME"._

- `[ ]` **Say in the README which OntoME snapshot aaao 2.2 and cpro 2.0
  are.** They are not the OntoME versions their numbers suggest:
  - `aaao 2.2` is an unnumbered snapshot between OntoME 2.0 (336) and
    2.3.1 (429). It has ZP130, which 2.3.x dropped, and lacks ZP133 and
    ZP134. Its ZP87 is "ascribes promisor" (2.3.x: "promissor"). Its header
    still says "Version 2.0".
  - `cpro 2.0` is a snapshot between OntoME 2.0 (339) and 2.3 (402). It has
    CP26–CP30, which OntoME 2.0 lacks, and lacks CP31. CP26 and CP30 have
    older labels than 2.3.
  - `mahero 1.0` is an older snapshot of an OntoME namespace with no
    published version (404); the current one adds C1 and MP4.

  Do not retag. Write it in the README's "Earlier bytes" style.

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
  `ontology-incompatible` errors. Owner, 2026-12-09: the project stays on
  crm 6.2 for now; follow up with its team later. Nothing to do here unless
  they stay on 6.2 for good and need 6.2-compatible extension versions.

## Done

- `[x]` **`-crm7` versions of the extensions that named CRM 6 terms**
  (2026-12-09): crmdig 3.2.1, crmgeo 1.2.1, crmpe 3.1.3, rdo 1.0, crminf
  0.7, crmarchaeo 2.1.1, crmtex 2.0 and dln 2.0, with namespaces 5 for
  dln's own addresses.
- `[x]` **SDHSS rebuilt from OntoME** (2026-12-09): sdh 1.2 and sdhso
  1.0-ontome, built by `tools/ontome_sdh.py`.
- `[x]` **`CLAUDE.md`** (2026-12-09): the rules and procedures for fixes and
  new versions.
- `[x]` **Audit of the other OntoME modules** (2026-12-09,
  `tools/ontome_audit.py`): aaao, admo, cpro, crmaaa, globo, mahero and pwro
  have none of the old SDHSS defects (no IRI declared twice, no reference
  that matches nothing, no label at odds with its IRI). crmaaa 1.5.4
  (OntoME 303), globo 1.0 (338), pwro 1.0 (337), cpro 2.3 (402) and admo
  1.0 (400) match their OntoME version exactly. aaao 2.2, cpro 2.0 and
  mahero 1.0 are in-between snapshots; see "Now".
