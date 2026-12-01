# Ars Zero 2.0.2 — Sustain

**✅ `COUNTED_EXACT` para registro estático — nova identidade própria.** +1 em relação às 12 capacidades anteriormente documentadas; as seis novas fichas somam **+6**.

- **ID exato:** `ars_zero:sustain_effect`.
- **Classe exata:** `com.github.ars_zero.common.glyph.SustainEffect`.
- **JAR:** `ars_zero-1.21.1-2.0.2.jar`, 6774561 bytes, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge 8703997.
- **Registro:** `ArsZero → ModGlyphs.registerGlyphs → GlyphRegistry.registerSpell` (prova [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242)).
- **Papel da mecânica no bytecode:** Sustentação temporal de entidades que aceitam extensão de lifespan; efeitos, custos e durações reais permanecem sujeitos a runtime.
- **Deduplicação:** identidade de glyph própria; não é staff, renderer, recipe, proxy, equipamento ou segunda execução do mesmo cast.

**⚠️ NÃO VERIFICADO:** custo/cooldown, requisitos de obtenção, configuração aplicada, execução no modpack, aquisição em Survival e comportamento multiplayer. Ars Zero mantém autoridade provider-native sobre cast e Source; Black Arcana permanece owner do seu runtime.

[Retornar ao inventário 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md). Registro factual clean-room, sem copiar código/recursos de terceiros.

---

## Contrato vigente 2.0.2 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito (AbstractEffect) de extensão de lifespan (raiz NEW); ID `ars_zero:sustain_effect`; classe `com.github.ars_zero.common.glyph.SustainEffect`; litais `sustain_effect` (1) e `Sustain` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.SustainEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` retorna no cliente (`isClientSide` 1), obtém a entidade (9), exige `!isRemoved` (21) e só atua quando a entidade implementa `ILifespanExtendable` (`instanceof` 38/46). `onResolveBlock` apenas confirma servidor (1) e não produz efeito.

3. **Efeitos primários e secundários:** chama `ILifespanExtendable.addLifespan(caster, SpellStats, SpellContext, SpellResolver)` (60). A descrição do livro afirma +1 tick por resolução e cita Voxels, Arcane Shields, Convergence, Block Groups e Source Jar Chargers; essa afirmação é texto do provider, não uma constante `iconst_1` no bytecode desta classe.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_0`; `defaultTier()` = TWO; `getSchools()` = MANIPULATION; `getCompatibleAugments()` = `Set.of(AugmentExtendTime)` (0/3). Nenhum `addDefaultAugmentLimits` é declarado nesta classe.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `SustainEffect.onResolveEntity` → `ILifespanExtendable.addLifespan` nas entidades compatíveis. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT: o aumento de lifespan é aplicado à entidade-alvo.

7. **Interoperabilidade e design de perks:** observáveis são o tipo-alvo (`ILifespanExtendable`) e ExtendTime. Um perk não deve estender lifespan fora desse contrato nem duplicar ticks; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.SustainEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Implementações concretas de `ILifespanExtendable`, valor efetivo de tick, config e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
