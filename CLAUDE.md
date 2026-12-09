# Working in pletka-io/ontologies

This repository holds the ontologies Pletka projects use, one Pletka v2
module per vocabulary prefix. Read `README.md` first: it describes the
layout, the module paths, the namespace table and `sums.txt`. This file says
how to change the repository: fixing a module, publishing a new version and
rebuilding the SDHSS modules from OntoME.

The open work is in `BACKLOG.md`. When you finish an item, change its
status there in the same commit.

## Rules

- **Never change a published version.** A version is a tag
  `<prefix>/v<version>` plus its `sums.txt` line, and projects pin both:
  `pletka mod get` refuses a version whose bytes no longer match its sums
  line. Never move or delete a pushed tag. Never edit or delete a
  `sums.txt` line. A fix is always a new version.
- **Keep the publisher's file as published.** `src/` holds the RDF as the
  publisher released it. A fix goes into a new file next to it, named after
  the new version (`CRMdig_v3.2.1-crm7.rdfs` next to `CRMdig_v3.2.1.rdfs`).
  Put an XML comment at the top saying what was changed and why. The new
  version's `ontology.yaml` points `sources` at the new file.
- **Name a fix version after what it fixes.** Use the upstream version plus
  a suffix: `3.2.1-crm7` is CRMdig 3.2.1 aligned to CIDOC CRM 7.1.3. Never
  invent the next upstream number (`3.2.2`): it would claim a release the
  publisher never made. Version strings are opaque to Pletka; there is no
  ordering.
- **One module per commit, in this order:** commit the module change,
  release it, then start the next module. `pletka ontology release` refuses
  a worktree with uncommitted changes, and it tags `HEAD`.
- **Commit messages** start with `<prefix> <version>: <what>`. The body
  says why. Do not add AI attribution lines.

## Publishing a new version of a module

```sh
# 1. change the module: new source file, ontology.yaml pointing at it
pletka ontology check . <prefix>            # the import gate; must say 0 errors
git add <prefix> && git commit -m "<prefix> <version>: ..."
# 2. tag HEAD and commit the sums.txt line
pletka ontology release <prefix> <version> .
# 3. publish both
git push origin main refs/tags/<prefix>/v<version>
```

`pletka ontology check .` without a prefix checks the whole repository; run
it before pushing a change to the namespace table.

**The namespace table is the exception.** `namespaces/` has no
`ontology.yaml`, so `pletka ontology release` refuses it. Release it by hand:

1. Commit the change to `namespaces/namespaces.yaml`, and the README's
   `require` example if it names the version.
2. Tag that commit: `git tag namespaces/v<n> <commit>`.
3. Get the hash from a scratch project that requires the new version.
   `pletka mod tidy` in that project writes the
   `github.com/pletka-io/ontologies/namespaces <n> <commit> h1:<hash>` line
   into its `pletka.sum`.
4. Add that line to `sums.txt` below the previous version's line, and
   commit it as `sums.txt: namespaces <n>`.

Before trusting a hash from step 3, check that the same method reproduces
an existing line (version 4's, for example).

**Line endings.** `core.autocrlf=input` strips carriage returns when a file
is committed. `pletka ontology release` hashes the working file, while
projects hash the committed one. A source file that contains `\r` therefore
gets a `sums.txt` hash that no project can match (`sum-mismatch`). Write new
source files with `\n` line ends only; `git ls-files --eol <file>` must show
`w/lf`.

## Fixing an extension against a newer base

CIDOC CRM 7 removed or renamed terms that older extensions still name, so
those extensions fail with `ontology-incompatible` in projects on crm
7.1.3. The `-crm7` versions repair them by these rules:

- A renamed term gets its new name: `E22_Man-Made_Object` becomes
  `E22_Human-Made_Object`.
- A removed term becomes its nearest ancestor in crm 6.2 that crm 7.1.3
  still has. `E47_Spatial_Coordinates` goes through the removed
  `E44_Place_Appellation` to `E41_Appellation`, and `P87i_identifies`
  becomes `P1i_identifies`. Find the chain in crm 6.2's `rdfs:subClassOf`
  and `rdfs:subPropertyOf`.
- A term whose meaning crm 7 split takes all the parts that together say
  what it said. crminf's `J2_concluded_that`, below the removed
  `P116_starts`, became a subproperty of both
  `P175_starts_before_or_with_the_start_of` and
  `P185_ends_before_the_end_of`.
- Some extensions use another extension's terms without requiring it
  (crmarchaeo and crmtex use crmsci 2.0). Add the missing `require`;
  leave the source as published.
- A term no crm version defines (dln's `E94_Space_primitive`) is removed,
  and the XML comment says so.
- When no rule gives a single clear answer, ask instead of guessing.

The `-crm7` versions published so far are: crmdig 3.2.1, crmgeo 1.2.1,
crmpe 3.1.3, rdo 1.0, crminf 0.7, crmarchaeo 2.1.1, crmtex 2.0 and dln 2.0.
Each commit message lists its renames.

To find which terms need fixing, run `pletka check` in a project that
requires the extension and crm 7.1.3. Every `ontology-incompatible` message
names the extension, the term and the missing base term.

## Testing a new version before you push it

Use a copy of a project that has the errors, and serve this clone in place
of GitHub:

```sh
git clone <project repo> /tmp/test && cd /tmp/test
export GIT_CONFIG_COUNT=1 \
  GIT_CONFIG_KEY_0="url.file://$HOME/path/to/ontologies.insteadOf" \
  GIT_CONFIG_VALUE_0=https://github.com/pletka-io/ontologies
pletka check .                                                   # before
pletka mod get github.com/pletka-io/ontologies/<prefix>@<version> .
pletka check .                                                   # after
```

Use a fresh `XDG_CACHE_HOME`, so no cached module answers instead of your
clone. Parent projects on git.pletka.io need read access there.

A project takes a new version through `pletka mod get`. That holds for an
extension it reaches only through a parent too, because the root's
`require` selects the version.

## SDHSS: rebuilding from OntoME

SDHSS Core (`sdh`) and SDHSS Social Life Core (`sdhso`) are published on
[OntoME](https://ontome.net), whose exports cannot be used as they come. Do
not fix them by hand. Rebuild them with the tool:

```sh
python3 -I tools/ontome_sdh.py . <core ns> <social-life ns> <crm-supplement ns> /tmp/sdh
```

Each OntoME namespace version has its own numeric id. The ones in use are
365 (SDHSS Core v1.2), 366 (Social Life Core v1.0) and 364 (the SDHSS CIDOC
CRM supplement). Find a new version's id on the namespace page at
ontome.net. The tool:

- downloads the RDFS exports
  (`https://ontome.net/api/namespaces-rdfs.rdf?namespace=<id>&withSpecificUri=1`);
- keeps only each module's own terms, without inverse properties or the
  export's copies of CRM terms;
- writes IRIs in the form projects already use,
  `https://sdhss.org/ontology/core/1.0/<code>_<English label>` (and
  `social-life/1.0/` for Social Life), so existing project paths keep
  working;
- repairs OntoME's export quirks: `rdfs:Property` (written as
  `rdf:Property`), `rdf:ressource` (read as `rdf:resource`) and carriage
  returns in comments;
- resolves CRM references against crm 7.1.3 by the rules above. A CRM
  supplement class becomes its nearest CRM superclass, and CRM 6 primitive
  values (E59–E62) become `rdfs:Literal`.

It prints every reference it mapped and every term that had no English
label. It stops on any reference it cannot resolve; settle those before
publishing. The same exports always give the same bytes.

Publish the output as new versions. The core module gets the OntoME
version (`sdh 1.2`). Social Life `1.0` was taken by an older hand-made
file, so its rebuild is `sdhso 1.0-ontome`. Point `sdhso`'s `require` at
the new `sdh`. Then test on a project that uses SDHSS terms (RLV, DPT):
every `sdhso:` term the project uses must still exist.

The tool drops inverse properties because the SDHSS files never had them.
The other OntoME modules (aaao, crmaaa, cpro, globo, pwro, mahero) keep
theirs (`ZP1i_…`), and projects may use them. Do not run `ontome_sdh.py` on
those modules: it would drop terms projects use. See `BACKLOG.md`.

To compare a published module with an OntoME version, run:

```sh
python3 -I tools/ontome_audit.py . <module>@<tag> <OntoME namespace id> /tmp/ontome
```

It reports IRIs declared twice with different labels, references into the
module's namespace that it does not declare, codes only one side has, and
labels that differ.

sdh 1.2 and sdhso 1.0-ontome were built by an earlier copy of the tool.
Their files differ from a fresh run only in the header comment.
