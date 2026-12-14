# Ars Hex 5.0.6 — Soul Shatter

Estado: **✅ `SHA_EXACT_BINARY_BEHAVIOR` — identidade de registry, parâmetros, escola, danos, augments e gate condicional comprovados no classfile do JAR físico**; **⚠️ execução/configuração/recipe/Survival condicionados**.

## Identidade e condicionamento

- **Identidade de registry no JAR físico 5.0.6:** `ars_hex:glyph_soul_shatter` (literal `glyph_soul_shatter` no constant pool #1/#2 de `EffectSoulShatter.class`).
- **Nome do glyph:** Soul Shatter.
- **Mod ID:** `ars_hex`; JAR instalado `ars_hex-1.21.1-5.0.6.jar`; SHA-256 físico `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`; 374.913 bytes.
- **Classfile auditado:** `com.alexthw.ars_hex.glyphs.EffectSoulShatter`; SHA-256 do classfile `0e4f6e499d57b81385bd8f13012efc8b9e7ec7421bc10eacc1a2e0f78b5ef8a3`; major version 65 (Java 21); flags `ACC_PUBLIC, ACC_SUPER`.
- **Registration:** exatamente um glyph provider-owned em `ArsNouveauRegistry.registerCompatGlyphs()`, condicionado a `ModList.isLoaded("malum")` (bytecode: invokestatic `ModList.isLoaded` + ifeq guard). Malum **está na modlist física**; logo o ramo de registro é elegível.
- **Tipo no bytecode:** `extends AbstractEffect implements IDamageEffect`. Tier II (`SpellTier.TWO` no constant pool). Mana base 30 (`ldc 30.0f` em `getManaCost`).
- **Dano source-default (constante de classfile):** `DAMAGE = 5.0` (constant pool `ldc2_w 5.0`); incremento de Amplify **Amplify +3.0** `AMP_VALUE = 3.0` (constant pool `ldc2_w 3.0`); **limite explícito de Amplify 2** (`iconst_2` + `if_icmpgt` em `getMaxAmplify`); augments compatíveis **Amplify e Dampen** (`getCompatibleAugments` retorna bits `1 | 2`).
- **Fórmula observada no bytecode (`applyEffect`):** `damage = DAMAGE + AMP_VALUE * spellStats.getAmpMultiplier()` antes do processamento host Ars/Malum; usa `SpellStats.getAmpMultiplier()` + `dmul` + `dadd`.
- **Dano e escola:** resolução por helper Ars `attemptDamage(...)` usando `VOODOO` de Malum (constant pool `MalumDamageTypes.VOODOO`). Enquanto Ars Elemental estiver carregado (como no pack), a escola bytecode-selecionada é **Necromancy** (`SpellSchools.NECROMANCY` no constant pool; `getSchool` retorna `NECROMANCY` condicional a `ArsElemental.isLoaded()`). Se Ars Elemental estiver ausente, a escola herdada não foi redefinida artificialmente.
- **Target exclusion:** o efeito não aplica sua resolução de dano a `ItemEntity` (`instanceof ItemEntity` guard em `applyEffect`).
- **Receita de aprendizado gerada no source e condicionada a Malum:** `ars_nouveau:glyph`, XP 55, insumos `ars_nouveau:manipulation_essence`, `malum:wicked_spirit` e `malum:soul_stained_steel_sword`. **Não** equivale a prova de receita disponível/funcional sob os datapacks e configs efetivos do pack.
- **Contagem:** **1/1 `SHA_EXACT_BINARY_BEHAVIOR` no registry binário**; **`COUNTED_EXACT`**; o objeto já estava contabilizado: **+0 novas identidades**.

## Fechamento de identidade (2026-12-14)

A auditoria binária física do classfile `EffectSoulShatter.class` (SHA-256 `0e4f6e499d57b81385bd8f13012efc8b9e7ec7421bc10eacc1a2e0f78b5ef8a3`) comprova:
- `EffectSoulShatter.INSTANCE` singleton (`static final` field #20)
- Literal `glyph_soul_shatter` no constant pool (#1/#2)
- `ArsHex.prefix("glyph_soul_shatter")` para `ResourceLocation` (invokestatic #3)
- `GlyphRegistry.registerSpell` com `SpellBuilder` tier II, mana 30, escola Necromancy condicional, `IDamageEffect` (invokedynamic + method handles)
- Gate `ModList.isLoaded("malum")` no registro (invokestatic + branch)

O claim histórico de "inspeção do JAR pendente" na ficha anterior referia-se ao checkpoint source-pinned 5.0.4b; não se aplica mais à **identificação estática 5.0.6**. Continua válida a pendência de execução física e aquisição.

**Rastreabilidade histórica 5.0.4b:** `COUNTED_EXACT` no ledger binário 5.0.4b ([EXACT-BINARY-GLYPH-5.0.4b.md](../EXACT-BINARY-GLYPH-5.0.4b.md)); SHA-1 físico 5.0.4b `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4`; source retarget `Alexthw46/Ars-Unity@b25528adf8c0135585cd6d654582efa147e0a227`; ficha consolidada histórica em [GLYPH-CARDS-5.0.4b.md](../GLYPH-CARDS-5.0.4b.md).

## Limites causais

A descrição pública associa Soul Shatter a liberação eventual de espíritos. Porém, a classe `EffectSoulShatter` auditada **não implementa fórmula/RNG explícito de spirit-release**: apenas solicita dano Voodoo ao host. Não inventar chance de drop, recurso entregue ou transação espiritual de Malum sem evidência de execução host-native.

**⚠️ NÃO VERIFICADO no runtime físico:** compatibilidade com Ars Nouveau 5.13.1, Ars Elemental 0.7.10.1, Iron's 3.16.3 e Lodestone 1.8.2, recipe/research efetiva, custo final, alcance, protections, Spirit Spoils, lifecycle, balance, no-server duplicate processing, scripts datapack e sucesso em Survival.

Ars Nouveau mantém autoridade sobre custos de mana, casting, resolver/context e dano Ars; Malum mantém tipo Voodoo, espíritos e eventual liquidação de recompensas. Ars Hex mantém o efeito de compatibilidade. Black Arcana não aplica segundo dano, segunda resolução de espíritos, novo mana ledger ou proc chain paralela. Qualquer bridge deve ser provider-causal, server-authoritative e **⛔ fail-closed** até hook/API comprovados.

## Evidência e proveniência

- Classfile SHA-256: `0e4f6e499d57b81385bd8f13012efc8b9e7ec7421bc10eacc1a2e0f78b5ef8a3` (extraído de `ars_hex-1.21.1-5.0.6.jar`)
- `javap -cp scratch/ars-hex-506 -p -c -v com.alexthw.ars_hex.glyphs.EffectSoulShatter` → `scratch/effect-soul-shatter-bytecode.txt`
- [Auditoria source do glyph e limite spirit-release](../GLYPHS.md) — histórico 5.0.4b
- [Registro condicional versus dormant](../REGISTRIES.md)
- [Aquisição exata no source](../ACQUISITION.md)
- [Riscos de integração e versões](../README.md)

**Clean-room:** somente identidades e parâmetros factuais da auditoria técnica de bytecode do JAR físico 5.0.6. Sem implementação, código, assets, tooltips ou prosa criativa copiados.