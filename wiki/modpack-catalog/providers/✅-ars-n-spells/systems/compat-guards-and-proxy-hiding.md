# Guards de compatibilidade e ocultação de proxies

**Estado 3.4.5:** ✅ contrato técnico estático certificado no JAR SHA-exato. Delta 3.4.3→3.4.5 adiciona guards explícitos para Chronomancy/Discerning The Eldritch e endurece hiding de proxies cross-cast.

## Contrato técnico estático — 3.4.5

1. **Identidade e proveniência:** `com.otectus.arsnspells.compat.ChronomancyCompat`, `com.otectus.arsnspells.compat.DiscerningEldritchCompat`, `com.otectus.arsnspells.spell.irons.ArsCrossProxyHiding`, `com.otectus.arsnspells.mixin.ArsNSpellsMixinPlugin`, `com.otectus.arsnspells.mixin.ars.MixinSpellResolverPreCast`, `com.otectus.arsnspells.compat.jei.IronsProxyRecipeHider`, `com.otectus.arsnspells.mixin.irons.MixinScrollItem`, `com.otectus.arsnspells.mixin.irons.MixinIronsArcaneAnvilRecipeMaker`. Provider `ars_n_spells` 3.4.5, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`. `events.RegenSynergyHandler` consome `ChronomancyCompat` apenas como guarda de freeze, mas a raiz/owner da sinergia de Source Jar é `systems/ambient-source-jar-synergy.md`.

2. **Ativação, causalidade e condições:** `ChronomancyCompat.isManaRegenFrozen(Player)` só atua para `ServerPlayer` quando `chronomancy` está carregado; resolve reflexivamente `com.chronomancy.temporal.TemporalPlayerRate.server(ServerPlayer)` (cache em campos `resolved/serverRateMethod`). Falha reflexiva/runtime/linkage => false. `DiscerningEldritchCompat.isSilenced(LivingEntity)` só atua com entidade e mod `discerning_the_eldritch`; resolve holder de efeito `discerning_the_eldritch:silence_potion_effect` no `BuiltInRegistries.MOB_EFFECT` e testa `hasEffect`. `ArsNSpellsMixinPlugin.shouldApplyMixin` aplica mixins por presença de classes-alvo e property `ans.gametest.castProbe`.

3. **Efeitos primários e secundários:** `MixinSpellResolverPreCast` cancela cast Ars quando `DiscerningEldritchCompat.isSilenced` é true. `RegenSynergyHandler` pula regen quando `ChronomancyCompat.isManaRegenFrozen` é true. `ArsCrossProxyHiding` identifica stacks proxy-only, neutraliza scroll proxy stray removendo `SPELL_CONTAINER` e informa se stack é container de spell; `IronsProxyRecipeHider`/mixins usam isso para esconder/neutralizar proxies.

4. **Parâmetros e fórmulas exatos:** limiar de freeze Chronomancy: `rate <= 1.0E-4` (double). IDs fixos: modid `discerning_the_eldritch`, efeito `silence_potion_effect`. Property de teste: `ans.gametest.castProbe`. Nenhum valor de config de usuário nesses guards.

5. **Grafo técnico e consumidores:** evento/mixin de cast → compat guard → decisão de bloquear/pular (`MixinSpellResolverPreCast` + `DiscerningEldritchCompat`; `ChronomancyCompat` é consumido por `RegenSynergyHandler` para freeze de regen, owner: `ambient-source-jar-synergy`). Container/scroll/proxy registry → `ArsCrossProxyHiding`/`MixinScrollItem`/`IronsProxyRecipeHider`/`MixinIronsArcaneAnvilRecipeMaker` → ocultação/filtro de proxy no scroll/JEI/Arcane Anvil. `ArsNSpellsMixinPlugin` → gate de aplicação de mixins por presença de classe/alvo/mod.

6. **Autoria, estado e persistência:** caches estáticos voláteis (`resolved`/method/holder) para resolução reflexiva/registry; sem persistência em disco.

7. **Interoperabilidade e design de perks:** fronteira defensiva de compatibilidade. Perks não devem contornar silêncio/freeze nem restaurar proxies ocultos. `NO_MUTATION`, fail-closed para indisponibilidade.

8. **Validação e pendências:** `javap -private -c` nas classes listadas; busca por referências de string/uso em classes extraídas confirmou consumidores (`RegenSynergyHandler`, `MixinSpellResolverPreCast`, `IronsProxyRecipeHider`, mixins/proxies). QA com Chronomancy/Discerning The Eldritch instalados: NOT_TESTED.
