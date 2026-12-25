# Ars Elemental 0.7.12.1 — Propagate Arc

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @156, `PropagatorArc.INSTANCE`, mana padrão 150, tier TWO. `data/ars_elemental/recipe/glyph_propagator_arc.json` · `ars_nouveau:glyph`. Inscrição com `exp=55` e `ars_nouveau:manipulation_essence` + `ars_elemental:glyph_arc_projectile`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** efeito propagador; ID `ars_elemental:glyph_propagator_arc`; classe `alexthw.ars_elemental.common.glyphs.PropagatorArc`, construtor offsets 0–5 com `ldc propagator_arc`/`Propagate Arc` e delegação a `ElementalAbstractEffect.<init>`; `INSTANCE` no init estático offsets 0–10; registro incondicional em `registerGlyphs()` offsets 156–159 via `register(INSTANCE)`. JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, 2.508.450 bytes; `ars_elemental`, MC 1.21.1 / NeoForge / Java 21.
2. **Ativação, causalidade e condições:** `onResolve` chama `copyResolver(...)` (offset 0 do método); `propagate` (offsets 0–330) cria `1 + stats.getBuffCount(AugmentSplit)` projéteis. O primeiro usa `PropagatorArc$1` no ponto de impacto com `setGravity(true)`; os demais usam `PropagatorArc$2` posicionados a partir de `BlockPos.containing(impact).relative(shooter.getDirection().getClockWise().getOpposite(), 2).offset(...)` e também com gravidade. Velocidade vem de `MethodArcProjectile.getProjectileSpeed(stats)`, direção de `IPropagator.getDirection(shooter, resolver, origin)`.
3. **Efeitos primários e secundários:** todos os projéteis são `EntityProjectileSpell` registrados via `Level.addFreshEntity` (offset 328). Com `AugmentExtract` ou `shooter instanceof FakePlayer`, dispara `shoot(dir.x, dir.y, dir.z, speed, 0.8f)` (offsets 275–295); caso contrário `shoot(shooter, shooter.getXRot(), shooter.getYRot(), 0.0f, speed, 0.3f)` (offsets 297–325). O resolver copiado é anexado ao projétil; nenhum dano é resolvido nesta classe.
4. **Parâmetros e fórmulas exatos:** mana default `150` (`sipush 150`); `SpellTier.TWO`; escola `MANIPULATION`; augments `Extract`, `Pierce`, `Split`, `Accelerate`, `Decelerate`, `Sensitive`. Sem `buildConfig` próprio. Constantes `1.62f` (normalização de `getEyeHeight`), `0.8f` e `0.3f` (dispersão) e o deslocamento `2` blocos são declaradas no `propagate`, não config medida.
5. **Grafo técnico e consumidores:** produtor `registerGlyphs` → `PropagatorArc.onResolve`/`copyResolver` → `propagate` → `MethodArcProjectile.getProjectileSpeed` + `IPropagator.getDirection` → `EntityProjectileSpell.shoot` → `Level.addFreshEntity`. Nenhum consumidor Black Arcana é criado.
6. **Autoria, estado e persistência:** autor Alexthw; `owner`/shooter e resolver são propagados por cópia. Classes anônimas `$1`/`$2` carregam o contexto; `N/A` para NBT/sincronização/reload próprios, com justificativa. Estado do projétil pertence à entidade.
7. **Interoperabilidade e design de perks:** observáveis são contagem `1+Split`, as duas origens, o gate Extract/FakePlayer, as dispersões `0.8f`/`0.3f`, a gravidade fixa, mana/tier/escola. Um perk não deve duplicar `addFreshEntity` nem trocar o resolver. Sem hook homologado. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** comandos e hashes no [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md); `javap -classpath $jar -p -s -c <classe>` no artefato SHA-exato. Corpo exato de `copyResolver`, comportamento do projétil, config efetiva, C2S e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Propagate Arc

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_propagator_arc` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — Propagator individualizado** · **⚠️ runtime, ID do registry e Survival pendentes**.

## Identidade e defaults source-pinned

- Nome na matriz editorial: **Propagate Arc**; categoria **Propagator**.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.

- **Tier:** II.
- **Mana source-default:** 150.
- **School:** Manipulation.
- **Compatible augments:** Arc Projectile set + Extract.
- **ResourceLocation individual:** **NÃO VERIFICADO na matriz preservada**. Não inferir `ars_elemental:glyph_...` do nome de display.

## Semântica e limites

A matriz não preserva uma observação comportamental adicional para esta entrada; não se deduz comportamento não evidenciado pelo nome.

O propagador reemite a cadeia provider-owned através de Ars context/resolver, e não inicia um segundo root cast Black Arcana.

**Authority:** Ars Nouveau/Ars Elemental retêm mana, Source, custos, spell grammar, execução, targeting, world effects e cleanup. Black Arcana não pode cobrar ou resolver novamente o mesmo cast, inserir segundo loop ou mutação. **⛔** Sem contrato real de hook/API, integração fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md) · [provider](../README.md). Clean-room: somente fatos registrados na auditoria do Black Arcana, sem código/assets upstream.

## Engenharia de perks — propagação e cadeia de cast

- **Classe:** [`PropagatorArc.java`](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/PropagatorArc.java), commit fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d.
- **Contrato:** `IPropagator` declara `getCastType=MethodArcProjectile.INSTANCE`; construtor registra o glyph em `EffectReset.RESET_LIMITS`. `onResolve` chama `copyResolver` para continuar a cadeia no novo local; `getTypeIndex=8`.
- **Quantidade:** `propagate` cria 1 projectile central e mais `getBuffCount(Split)` laterais, tipo `SPELL_PROJ_ARC`, com gravidade e `velocity=MethodArcProjectile.getProjectileSpeed(stats)`. Direção parte de `IPropagator.getDirection`; com Extract ou `FakePlayer` usa vetor de propagação, senão orientação do shooter.
- **Perks:** cada propagação usa resolver derivado e não é novo cast nem autoriza reset de mana/Mastery. `EffectReset.RESET_LIMITS` é gramática Ars, não mecanismo de poder ilimitado Black Arcana.
- **Status:** ✅ identidade do JAR e fonte consultada; ⚠️ equivalência da implementação no JAR, addons/servidor/clientes e limites físicos pendentes; ⛔ nenhuma integração RPG ou perk aprovada nesta branch. O Ars mantém autoridade sobre SpellResolver, mana e entidade.

---
