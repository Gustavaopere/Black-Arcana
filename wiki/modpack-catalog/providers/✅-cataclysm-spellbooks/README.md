# Cataclysm: Spellbooks — Catálogo (nível 2 estático)

- **Mod ID:** `cataclysm_spellbooks`
- **Versão modlist declarada:** `1.1.14-1.21` (`neoforge-rpg-skilltree` modlist)
- **JAR físico inspecionado (MODS_PATH):** `cataclysm_spellbooks-1.1.15-1.21.jar`
- **SHA1:** `2083d49ebb1d222b682f5082e315277a17365342`
- **SHA256:** `46e66d47204a5e4d68e146b23920255d6958a22b10371f7365716b427c75d290`
- **Size:** `1184270` bytes
- **Loader/MC:** NeoForge / MC 1.21.1 (mods.toml)
- **Autoridade (interoperabilidade):** provider + Iron's Spells controlam runtime/cast/cooldown/mana; Cataclysm fornece entidades/efeitos. Black Arcana só documenta (NO_MUTATION / fail-closed).

## Status
- **Universo de spells (identidade de registro):** 59 (`SpellRegistries`: 59 registerSpell + 59 new; 59 classes concretas em `spells/**` excl. `CSSpellAnimations`).
- **Fichas nível 2 (estático):** 59/59 criadas com evidência bytecode/javap do JAR 1.1.15.
- **Hooks mutadores:** NOT_VERIFIED. **QA físico:** NOT_TESTED.

## Divergência registrada
A modlist declara 1.1.14-1.21, mas o JAR físico instalado no MODS_PATH é 1.1.15-1.21. Os 59 IDs de spell coincidem com o catálogo 1.1.14 existente; esta passada reancorou o contrato estático no JAR físico 1.1.15 e registrou hashes. Não declarar paridade binária 1.1.14==1.1.15.

## Evidência
- `EXACT-1.1.15-PHYSICAL-ARTIFACT-AUDIT.md` (identidade/hash/universo/tabela).
- `EXACT-1.1.14-RELEASE-REVALIDATION.md` (baseline anterior 1.1.14, mantido para rastreabilidade).
- `spells/*.md` (59 fichas).
- Repro: `javap -private -c -s -classpath <jar> net.acetheeldritchking.cataclysm_spellbooks.registries.SpellRegistries` e classes `spells.<pkg>.<Spell>`.

## Limites
- Sem runtime execution, sem hooks mutadores, sem QA físico.
- Fórmulas de dano/área/entidades delegadas podem requerer leitura adicional por entidade Cataclysm.
