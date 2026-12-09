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

## Next

- `[~]` **crmsci 2.0 with crm 7.1.3.** Owner, 2026-12-09: projects on crm 7.1.3
  use crmsci 2.0. crmsci 1.2.6 requires crm 6.2, and its namespace lies
  inside crm's. 17 of the 18 projects that selected 1.2.6 move by landing
  `pletka mod get github.com/pletka-io/ontologies/crmsci@2.0`; tested on
  copies, no project gets more errors. One project stays on 1.2.6 until its
  modeller replaces `O13_triggers`, which 2.0 dropped. 1.2.6 is not
  retracted. Done when the landings are in.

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
- `[x]` **Every module checked against crm 7.1.3** (2026-12-09): the latest
  version of each of the 34 modules, in a scratch project with crm 7.1.3,
  namespaces 5 and defaults 1.3, has 0 errors (control: crmdig 3.2.1 shows
  its 4). frbroo 2.4 requires crm 6.2 and still checks clean with 7.1.3.
- `[x]` **README: which OntoME snapshot aaao 2.2, cpro 2.0 and mahero 1.0
  are** (2026-12-09), section "Modules from OntoME".
- `[x]` **Audit of the other OntoME modules** (2026-12-09,
  `tools/ontome_audit.py`): aaao, admo, cpro, crmaaa, globo, mahero and pwro
  have none of the old SDHSS defects (no IRI declared twice, no reference
  that matches nothing, no label at odds with its IRI). crmaaa 1.5.4
  (OntoME 303), globo 1.0 (338), pwro 1.0 (337), cpro 2.3 (402) and admo
  1.0 (400) match their OntoME version exactly. aaao 2.2, cpro 2.0 and
  mahero 1.0 are in-between snapshots; see "Now".
