# Ars Elemental 0.7.12.1 — Arc Projectile

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @138, `MethodArcProjectile.INSTANCE`, mana padrão 10, tier TWO. `data/ars_elemental/recipe/glyph_arc_projectile.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `minecraft:arrow` + `minecraft:snowball` + `minecraft:slime_ball` + `minecraft:ender_pearl`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** método de casting; ID `ars_elemental:glyph_arc_projectile`; classe `alexthw.ars_elemental.common.glyphs.MethodArcProjectile`, cujo construtor (offsets 0–8) passa os literais `arc_projectile` / `Arc Projectile` a `ElementalAbstractForm`; `INSTANCE` no init estático offsets 0–10. A recipe `glyph_\u0001` de `ElementalAbstractForm` (BootstrapMethods #0) e `ArsElemental.prefix` (offsets 71–77) provam a forma do ID. Registro incondicional em `ArsNouveauRegistry.registerGlyphs()` offsets 138–141 (`getstatic INSTANCE` + `register(AbstractSpellPart)`). Provider `ars_elemental`; JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; Minecraft 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onCast(ItemStack,LivingEntity,Level,...)` chama `summonProjectiles` e retorna `SUCCESS` (offset 10); `onCastOnEntity` também retorna `SUCCESS` (offset 17). `onCastOnBlock(UseOnContext,...)` obtém o player e retorna `SUCCESS` (offset 23), enquanto `onCastOnBlock(BlockHitResult,LivingEntity,...)` retorna `FAILURE` imediato (offsets 0–3). A invocação de projéteis não cria root cast nem novo evento de dano: cada entidade carrega o resolver derivado do feitiço.
3. **Efeitos primários e secundários:** `summonProjectiles` gera `1 + getBuffCount(Split)` entidades `MethodArcProjectile$1` (subclasse de `EntityProjectileSpell`) com `setGravity(true)` (offset 53) e `getType()` → `com.hollingsworth.arsnouveau.setup.registry.ModEntities.SPELL_PROJ_ARC` (offsets 12–17 da subclasse). Cada tiro usa `EntityProjectileSpell.shoot(Entity,FFFFF)` em offset 171 com `xRot`, `yRot` e velocidade ajustada; o deslocamento angular é `Math.round(i / 2.0d) * 5L * numSplits` (offsets 146–164). Pierce é descrito pelo próprio glyph como ricochete/atravesamento adicional no chão (string de config em offset 0), comportamento implementado na entidade; dano e status finais vêm do resolver filho, não de constante desta classe. Tentativa de spawn ≠ acerto em alvo.
4. **Parâmetros e fórmulas exatos:** mana default `10` (offsets 0–3); `SpellTier.TWO`; augments compatíveis `Pierce`, `Split`, `Accelerate`, `Decelerate`, `Sensitive` (offsets 1–38). `getProjectileSpeed(SpellStats)` = `Math.max(0.2f, 1.0f + stats.getAccMultiplier() / 2.0f)` (offsets 0–13). `buildConfig` (offsets 2–25) define `max_lifespan` default `60`, faixa `[0, 2147483647]`; o valor é lido pela entidade e não é duração garantida de voo. Config efetiva instalada: `NÃO VERIFICADO`.
5. **Grafo técnico e consumidores:** produtor `ArsNouveauRegistry.registerGlyphs` → `MethodArcProjectile` → `summonProjectiles` → `MethodArcProjectile$1`/`EntityProjectileSpell.shoot` → resolução do feitiço restante. `basicIgnores`/filtros de homing não são reutilizados aqui. Nenhum callback Black Arcana é criado.
6. **Autoria, estado e persistência:** autor do provedor Alexthw; owner é o `LivingEntity` caster/passado ao `shoot`. A classe não declara NBT, sincronização própria, reload ou persistência; `N/A` com justificativa de método stateless. Estado da entidade projétil é competência de `EntityProjectileSpell` no JAR `ars_nouveau-1.21.1-5.14.0.jar` e não foi reauditado além do callsite aqui citado.
7. **Interoperabilidade e design de perks:** pontos observáveis são mana/tier, os cinco augments, `max_lifespan`, a fórmula de velocidade e a cardinalidade `1+Split`. São alvos candidatos à documentação, **não hooks homologados**; alterar custo, velocidade ou contagem exigiria boundary provider-native e QA de nível 3. `NO_MUTATION`/fail-closed permanecem; não se apropria de mana, resolver ou colisão do provedor.
8. **Validação e pendências:** hashes, `jar tf`, `javap -p -s -c` de registry, método e subclasse são reproduzíveis conforme o [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md). Config implantada, recipes de aprendizado, C2S replay, colisão/multiplayer, herança de `EntityProjectileSpell` e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Arc Projectile

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_arc_projectile` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Cast method individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Arc Projectile**; categoria **Cast method**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 10.
- **Compatible augments:** Pierce, Split, Accelerate, Decelerate, Sensitive.
- **Source defaults:** max_lifespan 60s; speed `max(0.2, 1.0 + acc/2)`.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

Projetis e spell contexts downstream são filhos do cast original Ars, não novos casts independentes.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — propagação e cadeia de cast

- **Classe:** [`MethodArcProjectile.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/MethodArcProjectile.java), commit fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d.
- **Count/velocity:** `numSplits=getBuffCount(Split)` e loop `i=1;i<1+numSplits+1;i++` cria exatamente `1+numSplits` `EntityProjectileSpell` com tipo `SPELL_PROJ_ARC` e `setGravity(true)`. `velocity=max(0.2,1+accMultiplier/2)`; TTL config default `max_lifespan=60` segundos, efeito depende do executor.
- **Cast:** `onCast` cria projectiles e retorna `CastResolveType.SUCCESS`; o overload `onCastOnBlock(BlockHitResult,LivingEntity,...)` (caster não-player) retorna **FAILURE**, enquanto UseOnContext de player cria projectiles e retorna SUCCESS. Não confundir com suporte irrestrito em turrets.
- **Perks:** Pierce aumenta comportamento de ricochete/piercing downstream, não conta como casts extras; Split altera cardinalidade de entidades e exige budgets de lifecycle.
- **Status:** ✅ identidade do JAR e fonte consultada; ⚠️ equivalência da implementação no JAR, addons/servidor/clientes e limites físicos pendentes; ⛔ nenhuma integração RPG ou perk aprovada nesta branch. O Ars mantém autoridade sobre SpellResolver, mana e entidade.


---
