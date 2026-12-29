# Ars Elemental 0.7.12.1 — Phantom Grasp

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @24, `EffectPhantom.INSTANCE`, mana padrão 50, tier TWO. `data/ars_elemental/recipe/glyph_phantom_grasp.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e 2 × `minecraft:phantom_membrane` + `sauce:anima_essence`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito; ID `ars_elemental:glyph_phantom_grasp`; classe `alexthw.ars_elemental.common.glyphs.EffectPhantom`, construtor offsets 0–5 com `ldc phantom_grasp`/`Phantom Grasp` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 24–27 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolveEntity` exige `LivingEntity` e `ServerLevel` (offsets 4–32), retorna se alvo removido ou `health<=0` (offsets 34–41). Ramifica em `isInvertedHealAndHarm()` (offset 59): alvos invertidos são curados; os demais recebem dano via `attemptDamage` (offset 148) e, se aceito e o alvo for `Player`, exaustão (offsets 154–183). `canDamage` exige `IDamageEffect.canDamage` e que o alvo não seja `LivingEntity` com `isInvertedHealAndHarm()`.
3. **Efeitos primários e secundários:** cura = `GENERIC_DOUBLE + AMP_VALUE*stats.getAmpMultiplier()` (offsets 43–85), acrescida de `randomRolls(stats, server)` quando `stats.isRandomized()` (offsets 97–117), aplicada por `LivingEntity.heal` (offset 123). No ramo normal, dano mágico (`buildDamageSource` com `DamageTypes.MAGIC`, offsets 107–114) e exaustão de `2.5f*(1.5f+(float)ampMultiplier)` somente se dano aceito e alvo `Player` (offsets 169–183). Cura e dano são ramos mutuamente exclusivos do mesmo cast.
4. **Parâmetros e fórmulas exatos:** mana default `50`; `SpellTier.TWO`; escola `NECROMANCY`; augments `Amplify`, `Dampen`, `Fortune`, `Randomize`, com limite `Amplify=3` em `addDefaultAugmentLimits` (offsets 2–16). `buildConfig` offsets 7–25: `base_heal` default `3.0` (`addGenericDouble`) e `addAmpConfig(3.0)`. `randomRolls` depende de `Randomize`; faixa exata: `NÃO VERIFICADO`. Config efetiva: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `EffectPhantom.onResolveEntity` → `isInvertedHealAndHarm` → `heal` | `attemptDamage(MAGIC)` → `Player.causeFoodExhaustion`. `canDamage` delega a `IDamageEffect`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; alvo é a entidade do hit, caster vem do resolver. Classe declara `INSTANCE` e campos de config; `N/A` para NBT/sincronização/reload próprios, com justificativa. Saúde/exaustão são estado do alvo.
7. **Interoperabilidade e design de perks:** observáveis são o gate de inversão cura/dano, a fórmula `base_heal+amp*ampMultiplier`, o gate de dano aceito para exaustão, o limite de Amplify e a escola Necromancy. Um perk não deve curar e dano no mesmo alvo nem duplicar `heal`/`attemptDamage`. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Implementação de `randomRolls`, config efetiva, imunidades a `'MAGIC'`, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Phantom Grasp

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_phantom_grasp` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Efeito individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Phantom Grasp**; categoria **Efeito**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 50.
- **Schools:** Necromancy.
- **Compatible augments:** Amplify, Dampen, Fortune, Randomize.
- **Provider-specific defaults/limits:** base_heal 3; amplify 3; Amplify limit 3.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

**Observação individual na auditoria:** Phantom Grasp heals inverted-heal targets and uses equivalent magic damage against living targets; successful player damage also adds food exhaustion.

O Tier, a mana e os parâmetros acima são defaults do source, não medidas do cliente/servidor do pack.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — execução individual 0.7.10.1

- **Source commit:** [`EffectPhantom.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/EffectPhantom.java) na versão de código fixada, não prova binária dos métodos no JAR.
- **Branch invertido:** ignora alvo removido/morto. `healVal=GENERIC_DOUBLE.get()+AMP_VALUE.get()*ampMultiplier` defaults 3+3*amp; se `isInvertedHealAndHarm()`, cura a entidade e, quando Randomize, soma `randomRolls(stats,server)` ao valor.
- **Branch normal:** se não inverted, tenta `IDamageEffect.attemptDamage` com `DamageTypes.MAGIC`; se hit aceito e target é Player, chama `causeFoodExhaustion(2.5*(1.5+ampMultiplier))`. Amplify default limit 3.
- **Perks:** heal do undead, dano MAGIC e exaustão do player não podem receber o mesmo modificador universal nem provar proc de hit por mera resolução.
- **Status:** ✅ objeto com ID de JAR física comprovada e source observado; ⚠️ runtime, API host, config deploy e controle de claims ainda condicionados; ⛔ nenhum adapter RPG implementado, sem duplicação de settle/hit/Source/mana.

---
