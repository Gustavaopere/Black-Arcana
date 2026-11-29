# Mana Infusion

Registry identity at the official NeoForge 1.21.1 source baseline: `ars_n_spells:mana_infusion`.

## Evidence status

- Physical provider: Ars 'n' Spells `3.3.4`.
- Implementation evidence: official NeoForge `3.3.0` source pin `a9930223c96806e5d748ea69d02f9a32cab62de9`.
- **✅ 3.3.4 JAR static registry ID:** `ars_n_spells:mana_infusion`, class `com.otectus.arsnspells.rituals.ManaInfusionRitual`, gate `IRONS_GATED`; [dossier](../EXACT-BINARY-RITUALS-3.3.4.md), [audit #38336011675](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38336011675). Functional semantics/Survival remain ⚠️.

The 3.3.0 NeoForge registration handler registers this ritual when Iron's Spellbooks is loaded. Iron's is present in the current physical pack.

## Semantics

Mana Infusion is a one-shot ritual that resolves the provider's ritual recipient and grants a configured mana amount through `BridgeManager` rather than directly owning either host pool.

At the source baseline the mana grant therefore follows the active Ars 'n' Spells bridge routing rather than Black Arcana or the ritual itself becoming a separate mana authority.

This ritual uses the provider's one-shot `AnsRitual` lifecycle and its default **60 server-tick** completion interval.

## Deduplication boundary

Black Arcana must not mirror the grant into a second pool, independently choose which host pool receives it, or award a second grant after observing provider completion.

The configured amount, active routing mode and settlement remain provider-owned. If an exact 3.3.4 integration hook is needed, it remains fail-closed until that hook is verified on the installed artifact.

## Engenharia para perks — métodos source 3.3.3 (não 3.3.4)

- **Source 3.3.3 real:** [`ManaInfusionRitual.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/rituals/ManaInfusionRitual.java), commit `41fac17065c381104b17fdaab307d89ba21b49ab`; [`AnsRitual.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/rituals/AnsRitual.java) para o lifecycle e [`AnsConfig.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/config/AnsConfig.java) para defaults. O JAR físico 3.3.4 já teve **identidade/gate** verificados, porém seus métodos não são declarados equivalentes a este source.
- **Lifecycle:** herda `AnsRitual` server-only com completion default 60 ticks; `onEnd()` primeiro verifica mundo/server, então resolve `Player player=recipient()` (UUID do iniciador persistido ou fallback de proximidade segundo `RitualFeedback`), retorna se null.
- **Transação:** chama **uma vez** `BridgeManager.getBridge().addMana(player,AnsConfig.RITUAL_MANA_INFUSION_AMOUNT.get().floatValue())`. Valor default no source da linha 3.3.3 é **500.0** e faixa config 1..10000. Isso é amount enviado ao bridge, não mana *efetivamente recebida* depois de caps/regras host.
- **Perks:** Ars 'n' Spells decide a fonte/rota de mana, Black Arcana não cria pool alternativo nem concede 500 extra. Não recompensar 60 progress ticks como 60 infusões, e não inferir que a mesma função existe byte-idêntica no 3.3.4.
- **Estados separados:** ✅ identidade física 3.3.4, ✅ métodos localizados **na linha 3.3.3**, ⚠️ método exato 3.3.4/config instalada/teste Survival/CI ainda não demonstrados; ⛔ adapter RPG de custo/progressão/perk não implementado. Fonte somente para interoperabilidade, clean-room sem replicar implementação.

## Contrato técnico estático — certificação 3.4.3 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.3.jar`, SHA-1 `540b166576e47c5995e52b1389471846eecf881d`, SHA-256 `872c33575f3be24846c5a8f731f0bb79bcbdd39be4a43dce93e32953bb1192c4`. Evidência agregada: [EXACT-BINARY-3.4.3.md](../EXACT-BINARY-3.4.3.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** `ars_n_spells:mana_infusion`; classe `com.otectus.arsnspells.rituals.ManaInfusionRitual`; registrado em `RitualRegistryHandler.registerRituals()` offsets 34–37; `getRegistryName()` retorna `ars_n_spells`/`mana_infusion` (offsets 0–2 do método). Provider `ars_n_spells` 3.4.3, NeoForge/MC 1.21.1/Java 21. Tablet produzida por recipe `ars_nouveau:enchanting_apparatus` `recipe/apparatus/mana_infusion.json`, reagent `ars_nouveau:blank_parchment`, pedestais `source_gem_block`, `source_gem`, `irons_spellbooks:arcane_essence`, `c:logs/archwood`, custo 1500 Source, condicionada a `irons_spellbooks` carregado.

2. **Ativação, causalidade e condições:** registro condicional a `ModList.isLoaded("irons_spellbooks")` (offsets 26–33). Lifecycle `AnsRitual`: somente servidor, duração padrão `60` ticks (`durationTicks()`, `bipush 60`). `onEnd()` verifica mundo não nulo e `!isClientSide`, resolve o recipiente pelo iniciador persistido; sem recipiente, retorna sem efeito.

3. **Efeitos primários e secundários:** uma concessão de mana ao recipiente via `BridgeManager.getBridge().addMana(...)`. Isto é uma **tentativa** de grant roteada pelo bridge; o valor efetivamente creditado depende das regras do host/caps e da rota ativa, que permanecem provider-owned e não foram reimplementadas.

4. **Parâmetros e fórmulas exatos:** `AnsConfig.RITUAL_MANA_INFUSION_AMOUNT` lido em `ManaInfusionRitual.onEnd()` offset 32. Default `500.0`, faixa `1.0..10000.0`, definido em `AnsConfig` javap linhas 1947–1952. Duração 60 ticks. Nenhum dano, AOE ou multiplicador próprio observado nesta classe.

5. **Grafo técnico e consumidores:** `ManaInfusionRitual.onEnd()` → `AnsConfig.RITUAL_MANA_INFUSION_AMOUNT.get().floatValue()` → `BridgeManager.getBridge().addMana(Player,float)`. `AnsRitual.tick()` guarda `ServerLevel`. Consumidor final é o bridge ativo; `RitualFeedback` publica falhas de recipiente ao iniciador.

6. **Autoria, estado e persistência:** o iniciador é um `UUID` mantido por `AnsRitual` sob a tag privada `TAG_INITIATOR`; a resolução segue o fallback de proximidade de `RitualFeedback`. NBT completo, sincronização de rede e mudança de dimensão não foram verificadas individualmente (`NÃO VERIFICADO`), sem impacto na conclusão do contrato de grant único.

7. **Interoperabilidade e design de perks:** ponto observável é a callsite `BridgeManager.addMana`. Perks podem, no futuro, ler o pedido ou alterar parâmetros apenas através de boundary provider verificado; Black Arcana não deve criar pool alternativo, recreditar após conclusão do ritual ou tratar os 60 ticks como 60 infusões. `NO_MUTATION`/fail-closed até hook real ser homologado.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.rituals.ManaInfusionRitual` e `...RitualRegistryHandler`; `javap -p -s -c -constants com.otectus.arsnspells.config.AnsConfig`. Dossiê 3.4.3 com hashes na seção 1. Config efetiva, registro em instância real e QA de Survival permanecem pendentes.

**Estados separados:** ✅ contrato estático 3.4.3 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
