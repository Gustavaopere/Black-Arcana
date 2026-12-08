# Cracked Hourglass

**✅ Contrato técnico estático · Alshanex 5.1 · cooldown e atordoamento SHA-exatos.**

## 1. Identidade e proveniência

`alshanex_familiars:cracked_hourglass`, Curio na tag `curios:familiar_trinket`, registrado em `ItemRegistry.<clinit>()V` @351–362. Minecraft 1.21.1 / NeoForge / Java 21. Publisher 1171602/9681347, `alshanex_familiars-1.21.1_v5.1.jar`, 27.068.800 bytes, SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Versão declarada na modlist; igualdade física local não demonstrada. [Selo da sobrevivência](../../../../../docs/qa/alshanex_51_familiar_stun.json).

## 2. Ativação e condições

O handler de morte de familiar roda em HIGHEST no servidor. Exige vítima `AbstractSpellCastingPet`, dono `ServerPlayer`, conjunto Familiologist completo e UUID vinculado ao roster do dono. Só nesse ramo consulta `CurioUtils.isWearingCurio` para o item registrado (@111–122). O Curio precisa estar equipado; a prova não atribui efeito a um item apenas no inventário comum. O dono, não a vítima, fornece a condição de equipamento.

## 3. Efeitos primários e secundários

Reduz pela metade o tempo de atordoamento aplicado após a prevenção da morte pela armadura. O handler restaura a vida, cancela o evento e solicita stun; o item não realiza uma ressurreição separada nem duplica o evento. O ciclo de stun, cura na expiração, bloqueio de ações e persistência são compartilhados com [Familiologist — sobrevivência](../systems/familiologist-familiar-survival.md).

A [wiki do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) também descreve redução de cooldown de 10%. O replay 47588758355 confirmou `COOLDOWN_REDUCTION` +0,10 `ADD_MULTIPLIED_BASE` no slot FAMILIAR_TRINKET_SLOT, aplicado ao jogador equipado por `withAttributes`. O replay 47596409251 fechou os consumidores de cooldown do Iron’s 3.16.4. Não confundir com o contador de stun.

## 4. Parâmetros e fórmulas

`T = int32(20 × stunTimePerFamiliar × max(1, invocados))`; se o Curio estiver equipado, `T' = T / 2` com divisão inteira Java. Default de configuração: 5 segundos por familiar contado. Exemplos sem overflow: 1 → 50 ticks; 2 → 100; 3 → 150. A contagem é reconciliada no ServerLevel do dono, não pelo total global de pets armazenados; detalhes na ficha do sistema. O handler não lê raio, dano, mana ou cooldown do item e não debita o Curio. O efeito seleciona apenas a vítima elegível do evento.

Para cooldown de magia, seja C o valor efetivo de `irons_spellbooks:cooldown_reduction`, B o cooldown base em ticks retornado por AbstractSpell.getSpellCooldown e M o multiplicador de origem (SWORD: SWORDS_CD_MULTIPLIER convertido a float; demais: 1). `softCap(C) = C` para C ≤ 1,5; acima, `2 − 0,25/(C − 1)`. MagicManager calcula `(int)(B × (2 − softCap(C)) × M)` com conversão Java. Utils.applyCooldownReduction(int,LivingEntity) usa C=1 se entidade nula e não aplica M. ADD_MULTIPLIED_BASE +0,10 atua sobre a base do atributo, não é uma promessa de dez pontos percentuais sobre todo cooldown já modificado. O evento SpellCooldownAddedEvent.Pre pode alterar/cancelar o valor; SCROLL ou cancelamento não chegam ao settlement nativo observado. Depois do gate, o valor efetivo do evento é armazenado em PlayerCooldowns, enviado em SyncCooldownPacket e emitido no Post. Não confundir cooldown de cast com o contador de stun.

A receita `data/alshanex_familiars/recipe/alchemist_cauldron/cracked_hourglass.json` tem SHA-256 `646f5ddf5ef8b2762a43d3c18d93cc8bacfe9ddab9ecf30c8a50196b46c738f1` no selo. A auditoria remota #47588515021 decodificou a receita: tipo `irons_spellbooks:alchemist_cauldron_brew`, input `minecraft:clock`, base fluid `irons_spellbooks:timeless_slurry` amount 250, byproduct `alshanex_familiars:cracked_hourglass`, results vazio. A unidade e o settlement do fluido pertencem ao consumidor Iron's; a rota de loot permanece não verificada.

## 5. Grafo técnico e consumidores

- `net.alshanex.alshanex_familiars.registry.ItemRegistry.<clinit>()V`: @351–362 registra o nome e campo CRACKED_HOURGLASS; class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`.
- `net.alshanex.alshanex_familiars.event.FamiliarsStunHandler.onLivingDeath(Lnet/neoforged/neoforge/event/entity/living/LivingDeathEvent;)V`: @86 lê config, @111–122 item/consulta Curios, @131 divisão inteira, @139–151 vida/cancelamento/stun. Class SHA-256 `9e8e61530858f77e818c8dad30be0969384bc61772b623d3c7cead2d72b68a8e`.
- `net.alshanex.familiarslib.util.CurioUtils` usa inventário Curios e predicado de identidade de item; os vínculos de lambda 0 e 9 são fixados no selo. A auditoria remota confirmou `CrackedHourglassItem extends CurioBaseItem` (class SHA-256 `1797c27c64f04c4faa28f1312f2ffe9ba63653d9018704c2bbf857bdbed6245e`), construtor `()V` com stack 1 e raridade EPIC (@1–14). O registro em @354 liga a factory `ItemRegistry.lambda$static$19()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, não diretamente ao construtor. O replay 47588758355 confirmou o corpo: @4 construtor; @7 slot; @20–29 atributo, magnitude e operação; @33 withAttributes(String, AttributeContainer[]) retorna CurioBaseItem. [Dossiê](../EXACT-5.1-EQUIPMENT-CONSUMERS.md#cracked-hourglass).

- `CurioBaseItem.withAttributes(String,AttributeContainer[])` fixa slot e função; `getAttributeModifiers(SlotContext,ResourceLocation,ItemStack)` @1–30 exige slot igual e usa índice, senão delega. Lambda de atributos usa identificador slot/índice e AttributeContainer.createModifier; não aplica diretamente modificador ao pet.
- `MagicManager.getEffectiveSpellCooldown(AbstractSpell,Player,CastSource)I` @1–50 lê atributo, base, origem e soft cap; `Utils.applyCooldownReduction(ILivingEntity;)I` @1–27 trata entidade nula. `MagicManager.addCooldown(ServerPlayer,AbstractSpell,CastSource)V` @3–105 contém cálculo, evento, gates, armazenamento, pacote e Post. Localizadores completos no [replay](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## 6. Autoria, estado e persistência

A autoridade da elegibilidade e duração é Alshanex; FamiliarsLib mantém `DATA_STUNNED` e o contador de ticks salvo no NBT `IsStunned`/`StunTimer`. O efeito usa o equipamento no evento que inicia o stun. O handler não reavalia o item durante esse ciclo. Não há prova de recalcular duração ao retirar o Curio. O atributo próprio é fornecido pelo CurioBaseItem apenas no slot declarado; o cálculo nativo lê o valor efetivo do jogador ao solicitar cooldown. Não há evidência de reescrita retroativa do contador ao equipar ou retirar.

## 7. Interoperabilidade

Uma futura perk de redução de stun deve preservar a ordem de aplicação e evitar reduzir novamente um valor já dividido. O item modifica um contador do familiar e não o cooldown da magia nessa cadeia; a autoridade do Iron’s sobre cooldown deve ser preservada. Não atribuir crédito de morte, cura, mana ou Mastery ao item por mera presença.

## 8. Validação e pendências

[Prova existente, PR #1357](https://github.com/Gustavaopere/Black-Arcana/pull/1357) · [Sonda](../../../../../docs/qa/alshanex_51_familiar_stun.py) · [Selo](../../../../../docs/qa/alshanex_51_familiar_stun.json). Reusar os três publishers 5.1 / FamiliarsLib 2.1 / Iron's 3.16.4 fixados no selo. Replay remoto Switcheroo executado com os três JARs pinados no [job 145889137370](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588515021/job/145889137370), success, HEAD `1a67f478e6a4ef80e1c3e7419c2a617807322e67`. [Âncoras e receita](../EXACT-5.1-EQUIPMENT-DISCOVERY.json). Não houve download ou replay local. O replay [47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754) validou os consumidores do host e complementou as provas do stun. Aquisição por loot alternativa não selada; receita stock identificada. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`. Certificação limitada ao contrato estático.
