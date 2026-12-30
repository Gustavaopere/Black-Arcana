# Curio Spell Discount

## Evidence boundary

Artefato alvo: `ars_n_spells-3.4.5.jar` (SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`, 3.885.178 bytes). Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md) e [evidence-universe-closure-3.4.5.md](../evidence-universe-closure-3.4.5.md).

## Contrato técnico estático — 3.4.5

Escopo: `claim_scope="STATIC_TECHNICAL_CATALOG_ONLY"` (sem mutação/runtime).

1. **Identidade e proveniência:** raiz semântica única com dois handlers de host: `com.otectus.arsnspells.events.CurioDiscountHandler` (Ars Nouveau) e `com.otectus.arsnspells.compat.curios.IronsCurioDiscountHandler` (Iron's Spellbooks), usando `com.otectus.arsnspells.compat.curios.CuriosAccess`. Provider/modId `ars_n_spells` 3.4.5, NeoForge 1.21.1/Java 21, JAR SHA-exato.

2. **Ativação, causalidade e condições:** `CurioDiscountHandler` é `@EventBusSubscriber(modid="ars_n_spells")` e trata `SpellCostCalcEvent` em `EventPriority.LOW` (offsets 0–21 entrada/guardas): exige `context != null`, `ENABLE_CURIO_DISCOUNTS.get()` verdadeiro, `ModPresence.isLoaded("curios")` e caster `Player`. `IronsCurioDiscountHandler` é instância registrada manualmente no construtor de `ArsNSpells` apenas quando Iron's está carregado (`onIronsSpellCast`, offsets 0–8): mesmas guardas de config/Curios e `player != null`. Ambos contam itens curios com a tag `ars_n_spells:curio_spell_discount` (`CurioDiscountHandler.CURIO_SPELL_DISCOUNT_TAG`, `ItemTags.create`).

3. **Efeitos primários e secundários:** quando `matching > 0` e `perCurio > 0.0`, calcula desconto multiplicativo e reduz custo do cast no evento correspondente (`SpellCostCalcEvent.currentCost` ou `SpellOnCastEvent.setManaCost`). Sem curios correspondentes, sem alteração.

4. **Parâmetros e fórmulas exatos:** `matching = CuriosAccess.countTagged(player, TAG)`. `perCurio = AnsConfig.VIRTUE_RING_DISCOUNT.get()` (default 0.2, faixa 0.0..1.0). `maxTotal = AnsConfig.MAX_TOTAL_CURIO_DISCOUNT.get()` (default 0.5, faixa 0.0..1.0). `factor = pow(max(0.0, 1.0 - perCurio), matching)`; `factor = max(factor, 1.0 - maxTotal)`; `discounted = (int) max(original > 0 ? 1L : 0L, Math.round(original * factor))`. O custo mínimo preserva 1 quando o custo original é positivo. `ENABLE_CURIO_DISCOUNTS` default `true`. Tag default `data/ars_n_spells/tags/item/curio_spell_discount.json` inclui `#irons_spellbooks:school_focus` (`required:false`).

5. **Grafo técnico e consumidores:** produtores: eventos de custo/cast dos hosts. Consumidor de inventário: `CuriosAccess` (reflexão `top.theillusivec4.curios.api.CuriosApi.getCuriosInventory(LivingEntity)`, varre curios e `stack.is(tag)`; `initAttempted` impede novas tentativas após falha; qualquer exceção/ausência => 0). `IronsCurioDiscountHandler` referencia `CurioDiscountHandler.CURIO_SPELL_DISCOUNT_TAG` (mesma tag/mesma mecânica). `compat-guards` e registries não são donos da regra.

6. **Autoria, estado e persistência:** estado lido do jogador (equipamento Curios) no momento do evento. Não persiste estado próprio; sem NBT próprio.

7. **Interoperabilidade e design de perks:** boundary observável: tag de desconto, config de desconto por item e teto total. Futuros perks/itens podem adicionar itens à tag por datapack; alteração de fórmula/config requer caminho de config/admin e permanece `NO_MUTATION`/fail-closed quanto a hook mutador dedicado.

8. **Validação e pendências:** evidência estática por `javap` de `CurioDiscountHandler`, `IronsCurioDiscountHandler`, `CuriosAccess` e leitura da tag `data/ars_n_spells/tags/item/curio_spell_discount.json` no JAR. Config efetiva da instalação local: `NÃO VERIFICADO`. QA físico/runtime: `NOT_TESTED`. Hook mutador: `NOT_VERIFIED`.
