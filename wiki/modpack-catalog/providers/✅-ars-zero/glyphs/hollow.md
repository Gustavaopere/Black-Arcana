# Ars Zero 2.0.2 — Hollow

**✅ `COUNTED_EXACT` para registro estático — nova identidade própria.** +1 em relação às 12 capacidades anteriormente documentadas; as seis novas fichas somam **+6**.

- **ID exato:** `ars_zero:augment_hollow`.
- **Classe exata:** `com.github.ars_zero.common.glyph.augment.AugmentHollow`.
- **JAR:** `ars_zero-1.21.1-2.0.2.jar`, 6774561 bytes, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, CurseForge 8703997.
- **Registro:** `ArsZero → ModGlyphs.registerGlyphs → GlyphRegistry.registerSpell` (prova [Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242)).
- **Papel da mecânica no bytecode:** Modifica Geometrize para formar estruturas ocas, preservando a superfície externa.
- **Deduplicação:** identidade de glyph própria; não é staff, renderer, recipe, proxy, equipamento ou segunda execução do mesmo cast.

**⚠️ NÃO VERIFICADO:** custo/cooldown, requisitos de obtenção, configuração aplicada, execução no modpack, aquisição em Survival e comportamento multiplayer. Ars Zero mantém autoridade provider-native sobre cast e Source; Black Arcana permanece owner do seu runtime.

[Retornar ao inventário 22/22](../EXACT-BINARY-GLYPHS-2.0.2.md). Registro factual clean-room, sem copiar código/recursos de terceiros.

---

## Contrato vigente 2.0.2 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** augment (AbstractAugment / IFillAugment), raiz NEW; ID `ars_zero:augment_hollow`; classe `com.github.ars_zero.common.glyph.augment.AugmentHollow`; construtor privado com litais `augment_hollow` (1) e `Hollow` (6) via `ArsZero.prefix` (3); `INSTANCE` no init estático. Artefato `ars_zero-1.21.1-2.0.2.jar` (6.774.561 bytes; SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`; SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>`, `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>`, `jar tf <jar>` e `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.augment.AugmentHollow`. Todos os valores abaixo vêm do bytecode local SHA-exato; o texto anterior permanece como checkpoint histórico/source-pinned, sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.

2. **Ativação, causalidade e condições:** não declara `onResolve*`; é um augment passivo, ativado quando `EffectGeometrize.getCompatibleAugments()` o inclui (offset 8) e `addDefaultAugmentLimits()` o limita (6/12).

3. **Efeitos primários e secundários:** `getFillMode()` retorna `FillMode.HOLLOW` (offset 0 do método), sendo consumido pela geometria para preencher apenas a casca externa. Nenhuma mutação de bloco é executada por esta classe.

4. **Parâmetros e fórmulas exatos:** `getDefaultManaCost()` 0–2 = `bipush 10`; `defaultTier()` = THREE; não declara `getSchools()`, herdando o conjunto vazio do host 5.13.5 (`AbstractSpellPart.getSchools`, offsets 0–8); não declara `getCompatibleAugments()` próprio — o conjunto herdado não foi auditado neste lote (`NÃO VERIFICADO`). Limite declarado pelo consumidor: 1.

5. **Grafo técnico e consumidores:** `ModGlyphs.registerGlyphs()` → `GlyphRegistry.registerSpell` → `AugmentHollow` → `IFillAugment.getFillMode()` → `EffectGeometrize`/helpers de geometria. Nenhum consumidor Black Arcana é criado.

6. **Autoria, estado e persistência:** autor `com.github.ars_zero`; `INSTANCE` estático. `N/A` para NBT: o augment carrega apenas metadados de modo de preenchimento.

7. **Interoperabilidade e design de perks:** observável é o modo `HOLLOW`; um perk não deve gerar casca fora do consumidor de geometria nem ignorar o limite 1; fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.github.ars_zero.common.glyph.augment.AugmentHollow` e dossiê `../EXACT-BINARY-GLYPHS-2.0.2.md`. Implementação de `IFillAugment`/helpers de geometria, conjunto herdado de augments e QA físico: `NÃO VERIFICADO`. Config efetiva, manifests instalados, recipes implantadas, entidades executoras, claims/protection, networking, custo debitado, multiplayer e QA físico: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
