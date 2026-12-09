# Pletka ontologies

The ontologies that [Pletka](https://pletka.io) projects use, as Pletka v2
modules. Each directory is one module, one per vocabulary prefix:

```
crm/
  ontology.yaml     prefix, namespace, title, family, the bases it requires, its source files
  src/              the RDF as the publisher released it
```

The module path is `github.com/pletka-io/ontologies/<prefix>`. A version is a
tag `<prefix>/v<version>`, for example `crm/v7.1.3`. One exception: the
module `sdo` has prefix `sdoe`, because the namespace table binds `sdo` to
`https://schema.org/`.

While this repository has no outside users, a tag may still move to fix a
module's metadata; the source RDF never changes under a tag. Once it has
outside users, tags never move and a fix gets a new version.

## Using a module

Require it in a project's `pletka.mod`; `pletka mod tidy` resolves the
closure (an extension brings in the base it requires) and writes `pletka.sum`.

```yaml
require:
  - {module: github.com/pletka-io/ontologies/crm, version: 7.1.3}
  - {module: github.com/pletka-io/ontologies/crmsci, version: "2.0"}
  - {module: github.com/pletka-io/ontologies/namespaces, version: "5"}
  - {module: github.com/pletka-io/ontologies/defaults, version: "1.3"}
```

With crm 7.1.3, use crmsci 2.0: crmsci 1.2.6 requires crm 6.2.

`namespaces/` is the prefix table, itself a module. From version 3 it is
the vocabulary registry: one binding per prefix, the module that publishes
it, the address per module version where one differs (crmsci 1.2.6,
crmarchaeo 1.4.1), aliases that are read but never written, and hints, the
prefixes found in the wild that import rewrites (`sdo` and `schemaorg` to
`schema`, `nfdi` to `nfdicore`). A module's `ontology.yaml` agrees with its
binding. `defaults/` declares the W3C basics (`dc`, `dcterms`, `owl`, `rdf`,
`rdfs`, `skos`, `xsd`).

## Modules

| Module | Versions | Namespace |
|---|---|---|
| `crm` (CIDOC CRM) | 6.2, 7.1.3 | `http://www.cidoc-crm.org/cidoc-crm/` |
| `crmarchaeo` | 1.4.1, 2.1.1, 2.1.1-crm7 | `http://www.cidoc-crm.org/cidoc-crm/CRMarchaeo/` (1.4.1), `http://www.cidoc-crm.org/extensions/crmarchaeo/` (2.1.1) |
| `crmdig` | 3.2.1, 3.2.1-crm7 | `http://www.ics.forth.gr/isl/CRMdig/` |
| `crmgeo` | 1.2.1, 1.2.1-crm7 | `http://www.ics.forth.gr/isl/CRMgeo/` |
| `crminf` | 0.7, 0.7-crm7 | `http://www.ics.forth.gr/isl/CRMinf/` |
| `crmpe` | 3.1.3, 3.1.3-crm7 | `http://parthenos.d4science.org/CRMext/CRMpe.rdfs/` |
| `crmsci` | 1.2.6, 2.0 | `http://www.cidoc-crm.org/cidoc-crm/CRMsci/` (1.2.6), `http://www.cidoc-crm.org/extensions/crmsci/` (2.0) |
| `crmtex` | 2.0, 2.0-crm7 | `http://www.cidoc-crm.org/extensions/crmtex/` |
| `crmsurv` | 1.0.2 | `https://github.com/takinsolutions/crmsurv/` |
| `crmaaa` | 1.5.4 | `https://takin.solutions/ontologies/crmaaa/` |
| `mahero` | 1.0 | `https://takin.solutions/ontologies/mahero/` |
| `aaao` | 2.2 | `https://ontology.swissartresearch.net/aaao/` |
| `admo` | 1.0 | `https://ontology.swissartresearch.net/admo/` |
| `cpro` | 2.0, 2.3 | `https://ontology.swissartresearch.net/cpro/` |
| `pwro` | 1.0 | `https://ontology.swissartresearch.net/pwro/` |
| `sari` | 1.0 | `http://w3id.org/sari#` |
| `globo` | 1.0 | `https://w3id.org/globalise/ontology/` |
| `lrmoo` | 1.0 | `http://iflastandards.info/ns/lrm/lrmoo/` |
| `frbroo` | 2.4 | `http://iflastandards.info/ns/fr/frbr/frbroo/` |
| `edm` (Europeana Data Model) | 1.0-extended | `http://www.europeana.eu/schemas/edm/` |
| `la` (Linked Art) | 0.9 | `https://linked.art/ns/terms/` |
| `la-addons` | 1.0 | `https://linked.art/ns/addons/` |
| `geo` (GeoSPARQL) | 1.0 | `http://www.opengis.net/ont/geosparql#` |
| `dln` (DLNarratives) | 2.0, 2.0-crm7 | `https://dlnarratives.eu/ontology#` |
| `hdt` (Echoes HDT) | 1.1 | `http://isl.ics.forth.gr/ontology/echoes/` |
| `rdo` (Research Data Ontology) | 1.0, 1.0-crm7 | `http://ontologies.mpiwg-berlin.mpg.de/rdo/` |
| `sdh` (SDHSS Core) | 1.0, 1.2 | `https://sdhss.org/ontology/core/1.0/` |
| `sdhso` (SDHSS Social Life Core) | 1.0, 1.0-ontome | `https://sdhss.org/ontology/social-life/1.0/` |
| `spec` (RELEVEN) | 0.1 | `https://r11.eu/ns/spec/` |
| `so` (Similarity Ontology) | 0.1 | `https://r11.eu/ns/similarity/` |
| `nfdicore` | 3.0.0 | `https://nfdi.fiz-karlsruhe.de/ontology/` |
| `cto` | 3.0.0 | `https://nfdi4culture.de/ontology/` |
| `sdo` (NFDI4Culture schema extensions, prefix `sdoe`) | 0.2, 0.4 | `https://nfdi4culture.de/ontology/schema-extension#` |
| `knora-base` | 60 | `http://www.knora.org/ontology/knora-base#` |
| `dsm` (Knora standard models, flat) | 3 | `http://www.knora.org/ontology/standard-models#` |
| `defaults` (W3C basics) | 1.0, 1.3 | `https://pletka.io/ontologies/defaults/` |
| `namespaces` (prefix table; registry from 3) | 1, 2, 3, 4, 5 | |

A `-crm7` version is the upstream version aligned to CIDOC CRM 7.1.3: the
CRM 6 terms it named are renamed, the published source kept beside it.
`sdh 1.2` and `sdhso 1.0-ontome` are rebuilt from OntoME by
`tools/ontome_sdh.py`. `CLAUDE.md` describes how to make and publish such
versions.

## Earlier bytes of a version

Some source files changed without a new version number. Each earlier state
is its own commit before the tagged one, so a project that used it can pin
it by commit id (a 40-hex selector instead of a version):

| Module | Version | Earlier commits, oldest first |
|---|---|---|
| `crmsurv` | 1.0.2 | `17ad22da32dd174ea455a596b13ba3fab3d25053` |
| `cto` | 3.0.0 | `c56b8943e3da1b318a7f52848504208fabb928a6`, `4a86b0983e3fb55d3697705ee766e366d2484896` |
| `defaults` | 1.3 | `2262a298434aa495669bd302c54c3793367fd26a`, `ebe9a2f701f0525ad6ae9412430c9a5508daf043`, `af949c0c2947e89a656722b8822283954e4d559e` |
| `nfdicore` | 3.0.0 | `b94e6a2598cb04ee73cdd21f0cbfc58608db823d`, `7795cedc5a088ad4f899026af5a164616a47c6ea`, `b7d11b37a245062a0f9b9943bcba4d9d8db2ac05`, `27b4032e7701d7234c24d6378f7bbafc95b3632f` |
| `sdo` | 0.4 | `e415fdca7003935506d9b3057ad5cbf76a14922b` (supersedes `ae30c155a7d9a87da8bece57fa4c7771b9a0d05a`, same bytes, prefix `sdo`) |

## Modules from OntoME

Several modules come from [OntoME](https://ontome.net) exports. Each OntoME
version has a namespace id; `tools/ontome_audit.py` compares a module with
one. Three modules are not the OntoME version their number suggests: they
were exported from OntoME's ongoing namespace between two published
versions.

| Module | OntoME | What it is |
|---|---|---|
| `aaao` 2.2 | between 2.0 (336) and 2.3.1 (429) | has ZP130, which 2.3.x dropped; lacks ZP133 and ZP134; ZP87 is "ascribes promisor" (2.3.x: "promissor"); its header says "Version 2.0" |
| `cpro` 2.0 | between 2.0 (339) and 2.3 (402) | has CP26–CP30, which OntoME 2.0 lacks; lacks CP31; CP26 and CP30 have older labels |
| `mahero` 1.0 | ongoing (404), no published version | an older state; the current one adds C1 and MP4 |
| `crmaaa` 1.5.4, `cpro` 2.3, `globo` 1.0, `pwro` 1.0, `admo` 1.0 | 303, 402, 338, 337, 400 | the published version, term for term |
| `sdh` 1.2, `sdhso` 1.0-ontome | 365, 366 | rebuilt by `tools/ontome_sdh.py` |

## Licences

The RDF under each `src/` is the publisher's and keeps the publisher's
licence. This repository adds the `ontology.yaml` metadata and the
namespace table.

## Published sums

`sums.txt` lists every tagged version, and every earlier byte state above,
with its commit and content hash (`<module> <version or commit> <commit>
h1:<hash>`). `pletka mod get`, `download` and `tidy` compare a new
`pletka.sum` line with it, so a version means the same bytes in every
project. Once this repository has outside users, a line never changes.
