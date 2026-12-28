# Ars Elemental 0.7.12.1 — Propagate Homing

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @150, `PropagatorHoming.INSTANCE`, mana padrão 400, tier THREE. `data/ars_elemental/recipe/glyph_propagator_homing.json` · `ars_nouveau:glyph`. Inscrição com `exp=160` e `ars_nouveau:manipulation_essence` + `ars_elemental:glyph_homing_projectile`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito propagador; ID `ars_elemental:glyph_propagator_homing`; classe `alexthw.ars_elemental.common.glyphs.PropagatorHoming`, construtor offsets 0–5 com `ldc propagator_homing`/`Propagate Homing` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 150–153 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` chama `copyResolver(...)`; `propagate` (offsets 0–286) cria `1 + stats.getBuffCount(AugmentSplit)` entidades `EntityHomingProjectileSpell`. Velocidade de `MethodHomingProjectile.getProjectileSpeed(stats)`; direção de `IPropagator.getDirection(shooter, resolver, origin)` com fator `-1`. `basicIgnores(shooter, stats, context, resolver)` alimenta `setIgnored` (offsets 90–110).
3. **Efeitos primários e secundários:** com `AugmentDampen` aplica `setGravity(true)` (offsets 167–179). Com `Extract` ou `FakePlayer`, `shoot(dir.x, dir.y, dir.z, speed, 0.8f)` (offsets 185–222); caso contrário spread alternado: `yRot + round(index/2)*5*sign` e `xRot`, com `0.8f` (offsets 228–264). Todas as entidades são registradas via `Level.addFreshEntity` (offset 279, com `imul -1` no índice de iteração).
4. **Parâmetros e fórmulas exatos:** mana default `400` (`sipush 400`); `SpellTier.THREE`; escola `MANIPULATION`; augments `Extract`, `Pierce`, `Split`, `Accelerate`, `Decelerate`, `Sensitive`, `Dampen`. Sem `buildConfig` próprio. Constantes `0.8f`, `5` (passo de spread) e `round(index/2)` são declaradas no `propagate`, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `PropagatorHoming.onResolve`/`copyResolver` → `propagate` → `MethodHomingProjectile.getProjectileSpeed` + `basicIgnores` + `IPropagator.getDirection` → `EntityHomingProjectileSpell.shoot`/`setGravity` → `Level.addFreshEntity`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; `resolver.spellContext` é lido para `basicIgnores`. Lista de ignorados é estado do projétil. `N/A` para NBT/sincronização/reload próprios, com justificativa.
7. **Interoperabilidade e design de perks:** observáveis são contagem `1+Split`, o gate Extract/FakePlayer, o spread `round(index/2)*5*sign`, o gate Dampen→gravidade, a lista de ignorados, mana/tier/escola. Um perk não deve duplicar projéteis nem alterar a lista de ignorados. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo exato de `copyResolver`, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.


### Seleção de alvos na versão atual

`PropagatorHoming.propagate` @119–125 eleva a origem em 1. A lista básica @138 recebe `lambda$propagate$0` @147–152 antes de `setIgnored` @162. Sem Sensitive, o predicado local rejeita jogadores. Com Sensitive, ainda exclui jogadores criativos e espectadores. A propagação não chama `onCast` para acrescentar a lista de animais do dono. Dampen ativa gravidade @179. Extract ou FakePlayer seleciona vetor @222. Caso contrário usa ângulos @264. `addFreshEntity` @279.

`MethodHomingProjectile.basicIgnores` @0–123 exclui o próprio caster, mortos, `FamiliarEntity`, `FlashjackEntity`, invisíveis, aliados e os casos barrados por `GlyphEffectUtil.checkIgnoreFilters` quando há filtros no spell. Na 0.7.12.1 a restrição específica de jogadores fica nos três chamadores. O voo de `EntityHomingProjectileSpell.tickNextPosition` no Ars Nouveau 5.14.0 usa `TARGET_ID` no cliente. No servidor descarta alvos mortos ou com distância² > 50. Sem alvo, a cada 3 ticks procura o mais próximo na caixa inflada em 4 com distância² < 75 e passa pelo filtro `shouldTarget`. Uma lista nula ou qualquer predicado de exclusão verdadeiro rejeita a entidade. O disparo usa `max(0,2, 0,5 + getAccMultiplier()/5)` e dispersão 0,8. O ramo angular soma `round(i/2.0) × 5 × sinal alternado` a `yRot` e preserva `xRot`. Tentar inserir um projétil não prova impacto nem dano.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Propagate Homing

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_propagator_homing` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Propagator individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Propagate Homing**; categoria **Propagator**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** III.
- **Mana source-default:** 400.
- **School:** Manipulation.
- **Compatible augments:** Homing Projectile set + Extract.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O propagador reemite a cadeia provider-owned através de Ars context/resolver, e não inicia um segundo root cast Black Arcana.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — propagação e cadeia de cast

- **Classe:** [`PropagatorHoming.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/PropagatorHoming.java), commit fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d.
- **Contrato:** `IPropagator`, `getCastType=MethodHomingProjectile.INSTANCE`, `EffectReset.RESET_LIMITS.add(this)`, `onResolve→copyResolver`, typeIndex 8. `numSplits=1+getBuffCount(Split)` homing projectiles do mesmo resolver.
- **Alvos/direção:** cria `EntityHomingProjectileSpell`, aplica `MethodHomingProjectile.basicIgnores(...)`, Dampen→gravidade, velocity do método host `getProjectileSpeed`. Com Extract ou `FakePlayer` usa `IPropagator.getDirection(shooter,resolver,hitPos)`; senão yaw/pitch do caster com spread lateral.
- **Perks:** propagate + homing não deve produzir dupla atribuição de dano/custos/Mastery por spawn. Sem prova de persistência e callbacks do entity, modificação de targeting permanece condicionada.
- **Status:** ✅ identidade do JAR e fonte consultada; ⚠️ equivalência da implementação no JAR, addons/servidor/clientes e limites físicos pendentes; ⛔ nenhuma integração RPG ou perk aprovada nesta branch. O Ars mantém autoridade sobre SpellResolver, mana e entidade.

---
