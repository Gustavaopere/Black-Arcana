# GTBC's SpellLib - evidence and provenance

## Physical authority (installed, this pass)

- Installed JAR: gtbcs_spell_lib-3.1.2-1.21.1.jar
- SHA-1: c5a996ee83d7d59d46acad4f811f8ceb44822bb8 (local Get-FileHash -Algorithm SHA1, read-only)
- Size: 628332 bytes
- mods.toml: modId=gtbcs_spell_lib, ersion=3.1.2-1.21.1, license All rights reserved, deps 
eoforge [21.0.0-beta,), minecraft [1.21,1.22), irons_spellbooks [1.21-3.8.9,), geckolib [4.7,); mixin mixins.gtbcs_spell_lib.json; access transformer present.
- JAR content inspection: limited to entry names/metadata extraction needed for identity (META-INF/neoforge.mods.toml); no decompilation, no class signature inventory (ARR/clean-room).

## Prior repo evidence (2.2.0) — NOT the installed artifact

Prior catalog recorded gtbcs_spell_lib-2.2.0-1.21.1.jar (SHA-1 36cce8ab3117e89ae992a84a566d596709db2ffe, 308353 bytes, CurseForge file 8824651, hash-only audit PR #568). That evidence applies to 2.2.0 only and is retained as history.

## Version drift / fail-closed

Installed 3.1.2 differs in version/SHA-1/size from cataloged 2.2.0. Publisher equivalence and changelog semantics for 3.1.2 were **not** re-verified in this pass. Therefore semantic delta (+0) from 2.2.0 is **NOT reused**.

## License / clean-room posture

All Rights Reserved. No JAR decompilation, no bytecode analysis, no copied code/assets. Only hash/size/filename/mods.toml metadata used.
