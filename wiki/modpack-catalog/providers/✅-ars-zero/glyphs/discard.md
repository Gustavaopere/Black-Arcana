# Ars Zero 2.0.2 — Discard

**✅ `COUNTED_EXACT` para registro estático — nova identidade própria.** +1 em relação às 12 capacidades anteriormente documentadas; as seis novas fichas somam **+6**.

- **ID exato:** `ars_zero:discard_effect`.
- **Classe exata:** `com.github.ars_zero.common.glyph.DiscardEffect`.
- **JAR:** `ars_zero-1.21.1-2.0.2.jar`, 6774561 bytes, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge 8703997.
- **Registro:** `ArsZero → ModGlyphs.registerGlyphs → GlyphRegistry.registerSpell` (prova [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242)).
- **Papel da mecânica no bytecode:** Remoção de entidades não vivas elegíveis; o provider mantém regras específicas de blacklist, ainda sem confirmação de config implantada.
- **Deduplicação:** identidade de glyph própria; não é staff, renderer, recipe, proxy, equipamento ou segunda execução do mesmo cast.

**⚠️ NÃO VERIFICADO:** custo/cooldown, requisitos de obtenção, configuração aplicada, execução no modpack, aquisição em Survival e comportamento multiplayer. Ars Zero mantém autoridade provider-native sobre cast e Source; Black Arcana permanece owner do seu runtime.

[Retornar ao inventário 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md). Registro factual clean-room, sem copiar código/recursos de terceiros.

---

## Contrato vigente 2.0.2 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito (AbstractEffect) de descarte (raiz NEW); ID `ars_zero:discard_effect`; classe `com.github.ars_zero.common.glyph.DiscardEffect`; litais `discard_effect` (1) e `Discard` (6); `INSTANCE` no init estático (7). Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.DiscardEffect`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** `onResolveEntity` retorna no cliente (1–7), exige entidade não-nula (9/16–19), rejeita `LivingEntity` (`instanceof` 22/25), obtém a chave em `BuiltInRegistries.ENTITY_TYPE` (29–37) e respeita a lista de blacklist (49–105) e `isRemoved` (90–96). `onResolveBlock` não é declarado nesta classe.

3. **Efeitos primários e secundários:** após os gates, chama `triggerResolveEffects` na posição da entidade (104/110) e `Entity.discard()` (113/115). `buildConfig` cria a seção `discard` (11/32), define `blacklist` com valor padrão `List.of("minecraft:tnt")` (46–58) e documenta o formato `namespace:entity_id`; o valor efetivamente carregado no pack não foi testado. `triggerResolveEffects` instala `DiscardTimeline` (18/25), `createStaticEmitter` (34) e `ConfiguredSpellSound.playSound` (70).

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–1 = `iconst_5`; `defaultTier()` = TWO; `getSchools()` = MANIPULATION; `getCompatibleAugments()` 0–3 = `Set.of()` (vazio). Nenhum limite de augment é declarado.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `DiscardEffect.onResolveEntity` → `triggerResolveEffects` → `DiscardTimeline`/som e `Entity.discard()`. O blacklist é lido de `ModConfigSpec$ConfigValue`.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` e campo `BLACKLIST`. `N/A` para NBT: o descarte não persiste estado no glyph.

7. **Interoperabilidade e design de perks:** observáveis são o blacklist configurável e o fato de só descartar entidades não-vivas. Um perk não deve usar este efeito para remover entidades protegidas ou vivo; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.DiscardEffect` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Lista de blacklist efetiva, entidades de voxel, responsible behavior e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
