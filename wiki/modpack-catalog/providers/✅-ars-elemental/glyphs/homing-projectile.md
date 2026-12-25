# Ars Elemental 0.7.12.1 — Homing Projectile

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @132, `MethodHomingProjectile.INSTANCE`, mana padrão 75, tier THREE. `data/ars_elemental/recipe/glyph_homing_projectile.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `minecraft:nether_star` + `ars_nouveau:manipulation_essence` + `ars_nouveau:dowsing_rod` + `minecraft:ender_eye`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** método de casting; ID `ars_elemental:glyph_homing_projectile`; classe `alexthw.ars_elemental.common.glyphs.MethodHomingProjectile`, construtor offsets 0–8 com os literais `homing_projectile` / `Homing Projectile` → `ElementalAbstractForm`, `INSTANCE` no init estático offsets 0–10; recipe `glyph_\u0001`; registro incondicional em `registerGlyphs()` offsets 132–135. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onCast(ItemStack,LivingEntity,Level,...)` monta a lista de ignores com `basicIgnores(...)` (offsets 0–10), acrescenta predicates de player ou de `ISummon` conforme o caster (offsets 15–115) e chama `summonProjectiles` antes de retornar `SUCCESS` (offset 121). `onCastOnEntity` retorna `SUCCESS` (offset 17); `onCastOnBlock(UseOnContext,...)` delega `onCast` com o player e retorna `SUCCESS` (offset 26); `onCastOnBlock(BlockHitResult,LivingEntity,...)` retorna `FAILURE` imediato (offsets 0–3). A seleção final de alvo pertence à entidade, não a esta classe.
3. **Efeitos primários e secundários:** `summonProjectiles` cria `1 + getBuffCount(Split)` entidades `EntityHomingProjectileSpell` (offsets 0–32), registra `setIgnored(list)` em offset 122 e aplica `setGravity(true)` somente com Dampen (offsets 52–59). Cada tiro usa `EntityHomingProjectileSpell.shoot(Entity,FFFFF)` em offset 161 com `yRot + Math.round(i/2.0d)*5L*dir`, rotação x do caster, `0.0F`, velocidade e `0.8F`; o sinal `dir` alterna entre `-1` e `+1` (offsets 65–66 e 164–168). `Level.addFreshEntity` em offset 176 concretiza o spawn. `basicIgnores` (offsets 9–143) inclui predicates de stats, caster, time/aliados e, quando a spell contém filtros, `GlyphEffectUtil.getFilters(...)` (offset 174); o texto do glyph declara que players só são alvo com Sensitive. Tentativa de spawn ≠ acerto em alvo.
4. **Parâmetros e fórmulas exatos:** mana default `75` (offsets 0–3); `SpellTier.THREE` (offsets 0–3); augments `Pierce`, `Split`, `Accelerate`, `Decelerate`, `Sensitive`, `Dampen` (offsets 0–45). `addDefaultAugmentLimits` offsets 0–34 fixa `Pierce=1` e `Dampen=1`. `getProjectileSpeed(SpellStats)` = `Math.max(0.2f, 0.5f + stats.getAccMultiplier()/5f)` (offsets 0–15). `buildConfig` offsets 13–25 define `max_lifespan` default `30`, faixa `[0, 2147483647]`. Config efetiva instalada: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `ArsNouveauRegistry.registerGlyphs` → `MethodHomingProjectile.onCast` → `basicIgnores`/`GlyphEffectUtil.getFilters` → `summonProjectiles` → `EntityHomingProjectileSpell.setIgnored`/`shoot` → `Level.addFreshEntity` → resolução do feitiço restante. Nenhum callback Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; caster é o `LivingEntity` passado a `shoot`. A lista de predicates é estado transitório por cast, não NBT. A classe não declara sincronização, reload ou persistência próprios: `N/A` com justificativa. O estado interno de busca da entidade pertence ao Ars Nouveau e não foi reauditado além dos callsites aqui citados.
7. **Interoperabilidade e design de perks:** observáveis são mana/tier, os seis augments, os limites 1/1, `max_lifespan`, a fórmula de velocidade, a cardinalidade `1+Split` e o gate de Sensitive para players. São alvos candidatos à documentação, **não hooks homologados**; alterar custo, velocidade, ignores ou contagem exigiria boundary provider-native e QA de nível 3. `NO_MUTATION`/fail-closed permanecem.
8. **Validação e pendências:** hashes, `jar tf` e `javap -p -s -c` de registry, método e callsites são reproduzíveis conforme o [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, tags, C2S/multiplayer e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.


### Seleção de alvos na versão atual

`onCast` @10–24 chama a lista básica e acrescenta `lambda$onCast$5`. Sem Sensitive, o predicado local rejeita jogadores. Com Sensitive, ainda exclui jogadores criativos e espectadores. As verificações adicionais para invocações e animais do jogador ou de mesmo dono estão em @31–115. `summonProjectiles` @130 recebe a lista.

`MethodHomingProjectile.basicIgnores` @0–123 exclui o próprio caster, mortos, `FamiliarEntity`, `FlashjackEntity`, invisíveis, aliados e os casos barrados por `GlyphEffectUtil.checkIgnoreFilters` quando há filtros no spell. Na 0.7.12.1 a restrição específica de jogadores fica nos três chamadores. O voo de `EntityHomingProjectileSpell.tickNextPosition` no Ars Nouveau 5.14.0 usa `TARGET_ID` no cliente. No servidor descarta alvos mortos ou com distância² > 50. Sem alvo, a cada 3 ticks procura o mais próximo na caixa inflada em 4 com distância² < 75 e passa pelo filtro `shouldTarget`. Uma lista nula ou qualquer predicado de exclusão verdadeiro rejeita a entidade. O disparo usa `max(0,2, 0,5 + getAccMultiplier()/5)` e dispersão 0,8. O ramo angular soma `round(i/2.0) × 5 × sinal alternado` a `yRot` e preserva `xRot`. Tentar inserir um projétil não prova impacto nem dano.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Homing Projectile

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_homing_projectile` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Cast method individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Homing Projectile**; categoria **Cast method**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 75.
- **Compatible augments:** Pierce, Split, Accelerate, Decelerate, Sensitive, Dampen.
- **Source defaults:** Pierce limit 1; Dampen limit 1; max_lifespan 30s; speed `max(0.2, 0.5 + acc/5)`.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

Projetis e spell contexts downstream são filhos do cast original Ars, não novos casts independentes.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — propagação e cadeia de cast

- **Classe:** [`MethodHomingProjectile.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/MethodHomingProjectile.java), commit fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d.
- **Count/velocity:** `numSplits=1+getBuffCount(Split)`, velocidade `max(0.2f,0.5f+accMultiplier/5.0f)`; Dampen ativa gravidade nas entidades. TTL configurável default `max_lifespan=30s`, não duração garantida de hit.
- **Filtros concretos:** `basicIgnores` exclui caster, mortos, `FamiliarEntity`, `FlashjackEntity`, invisíveis e aliados. Sem Sensitive exclui Players; para caster Player filtra summons/pets próprios, para caster ISummon filtra summons/pets do mesmo owner, e aplica filtros na cadeia via `GlyphEffectUtil.getFilters(...)/checkIgnoreFilters(...)`.
- **Admissão:** `onCastOnBlock` sem player em formato `BlockHitResult` retorna FAILURE; player/entidade usa summons. **Perks:** Sensitive habilita elegibilidade de Players mas não permite burlar PvP policy; cada projectile continua parte do cast raiz.
- **Status:** ✅ identidade do JAR e fonte consultada; ⚠️ equivalência da implementação no JAR, addons/servidor/clientes e limites físicos pendentes; ⛔ nenhuma integração RPG ou perk aprovada nesta branch. O Ars mantém autoridade sobre SpellResolver, mana e entidade.


---
