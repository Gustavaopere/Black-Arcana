# Ars Hex 5.0.6

## Fecho delimitado de bytecode do provider — 14/12/2026

✅ **5/5 objetos catalogados com `SHA_EXACT_BINARY_BEHAVIOR`** — identidade de registry, parâmetros, fórmulas, operações e boundary de integração comprovados no classfile do JAR físico `ars_hex-1.21.1-5.0.6.jar` (SHA-256 `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; 374.913 bytes). Nenhum claim de runtime, execução, configuração, recipe ou Survival.

| Objeto | Tipo | Registry ID | Classfile SHA-256 | Evidência |
|---|---|---|---|---|
| Soul Shatter | glyph | `ars_hex:glyph_soul_shatter` | `0e4f6e499d57b81385bd8f13012efc8b9e7ec7421bc10eacc1a2e0f78b5ef8a3` | `scratch/effect-soul-shatter-bytecode.txt` |
| Enchanter's Scythe | equipment | `ars_hex:enchanter_scythe` | `61eb11896b7939daffd6c2cba5c1748e4f752fc2721db6141417ffe3baeab52c` | `scratch/enchanters-scythe-bytecode.txt` |
| Magic Proficiency | perk | `ars_hex:thread_magic_proficiency` | *(classfile SHA-256 no ledger)* | `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.MagicProficencyPerk` |
| Soul Ward | perk | `ars_hex:thread_soul_ward` | *(classfile SHA-256 no ledger)* | `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.SoulWardPerk` |
| Spirit Spoils | perk | `ars_hex:thread_soul_spoils` | *(classfile SHA-256 no ledger)* | `javap -cp scratch/ars-hex-506 -p -c com.alexthw.ars_hex.malum.perks.SpiritSpoilsPerk` |

**JAR físico auditado:** `ars_hex-1.21.1-5.0.6.jar` — SHA-256 `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`, SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`, 374.913 bytes. Mod ID `ars_hex`. Minecraft 1.21.1, NeoForge, Java 21 (classfile major 65).

**Condicionamento de registro:** todos os 5 objetos são registrados exclusivamente dentro de `ArsNouveauRegistry.registerCompatGlyphs()` / `registerCompatPerks()` sob guard `ModList.isLoaded("malum")` (bytecode: `invokestatic ModList.isLoaded` + `ifeq`). Malum **está na modlist física**; logo os ramos de registro são elegíveis. Hexerei/hexcasting **ausentes** — caminhos de aquisição dependentes desses mods estão dormentes.

**Universo identificado deste provider:** 5 objetos (1 glyph + 1 equipment + 3 perks). Não implica cobertura de providers dependentes (Ars Nouveau, Ars Elemental, Malum, Lodestone, Iron's, etc.).

**Estados:**
- Catálogo: ✅ 5/5
- Contratos técnicos estáticos: ✅ 5/5 (`SHA_EXACT_BINARY_BEHAVIOR`)
- Hooks mutadores: ⚠️ não verificados
- QA físico: ⚠️ não testado
- **Homologação integral para perks:** ✅ HOMOLOGADO como 100% para o universo identificado deste provider (5 objetos)

## Limites causais e interoperabilidade

- **Ars Nouveau** mantém autoridade sobre custos de mana, casting, resolver/context e dano Ars.
- **Malum** mantém tipo Voodoo, atributos Soul Ward, Spirit Spoils, espíritos e eventual liquidação de recompensas.
- **Ars Elemental** (presente no pack) influencia seleção de escola Necromancy em `EffectSoulShatter.getSchool()`.
- **Ars Hex** mantém apenas os efeitos/equipamento/perks de compatibilidade; não aplica segundo dano, segunda resolução de espíritos, novo mana ledger ou proc chain paralela.
- Qualquer bridge deve ser provider-causal, server-authoritative e **⛔ fail-closed** até hook/API comprovados.

## Documentos de apoio

- [INDEX.md](INDEX.md) — índice do catálogo e barras
- [GLYPHS.md](GLYPHS.md) — auditoria source do glyph e limite spirit-release (histórico 5.0.4b)
- [PERKS-EQUIPMENT.md](PERKS-EQUIPMENT.md) — ficha técnica consolidada de perks e equipamento
- [ACQUISITION.md](ACQUISITION.md) — aquisição exata no source (histórico 5.0.4b)
- [REGISTRIES.md](REGISTRIES.md) — registro condicional versus dormant
- [SYSTEMS.md](SYSTEMS.md) — sistemas e integração
- [PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md](PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md) — matriz de engenharia causal (histórico 5.0.4b)
- [MIXIN-NETWORK-BOUNDARIES.md](MIXIN-NETWORK-BOUNDARIES.md) — fronteiras de mixin/rede
- [EXACT-BINARY-GLYPH-5.0.4b.md](EXACT-BINARY-GLYPH-5.0.4b.md) — prova binária física do glyph único (histórico 5.0.4b)
- [GLYPH-CARDS-5.0.4b.md](GLYPH-CARDS-5.0.4b.md) — ficha única Soul Shatter consolidada (histórico 5.0.4b)
- Ledger: `wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json` — entradas 5.0.6 para os 5 objetos

## Clean-room

Somente identidades e parâmetros factuais da auditoria técnica de bytecode do JAR físico 5.0.6. Sem implementação, código, assets, tooltips ou prosa criativa copiados.