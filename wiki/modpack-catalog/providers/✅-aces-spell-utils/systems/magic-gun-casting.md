# MagicGunItem — invocação do spell selecionado

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade técnica e fonte

- [`MagicGunItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/MagicGunItem.java) — `items/weapons/MagicGunItem.java`
- [`AcesSpellUtilsServerEvents.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java) — `events/AcesSpellUtilsServerEvents.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`MagicGunItem extends MagicSwordItem`, com `isHeavyGun()` default `true` e getters de cooldown ativos/passivos default `0`. Esses getters alimentam tooltip; a classe não adiciona cooldown real, balística ou munição. No handler `onUseItem(PlayerInteractEvent.RightClickItem)`, light aceita ambas as mãos; heavy só entra em MAIN_HAND. Heavy em offhand não passa por esses ramos ([base][gun-base], [light][gun-light], [heavy][gun-heavy]).

Cada ramo lê a **seleção atual global** do `SpellSelectionManager`; retorna se null/EMPTY e calcula `getLevelFor(selectedLevel, player)`. Não exige que a seleção pertença ao container da arma. CastSource vem da opção selecionada, enquanto o slot de equipamento vem da mão usada: light MAINHAND/OFFHAND por ordinal, heavy MAINHAND. Cada ramo alcançado chama uma vez `attemptInitiateCast(itemStack, spellLevel, level, player, selectionOption.getCastSource(), true, slot)` ([light][gun-light], [heavy][gun-heavy]).

O trecho cliente retorna cedo por mana visual insuficiente/cooldown/aprendizado quando não está conjurando; se já está conjurando apenas solicita CONSUME e **continua** até a tentativa host. Não há gate servidor global no handler. Após a tentativa, true define CONSUME, false FAIL, e o evento é cancelado; retornos anteriores não chegam a esse cancelamento. Isso descreve o fluxo Ace, sem substituir a autoridade servidor/contrato de retorno do Iron's ([light][gun-light], [heavy][gun-heavy]).

## Targeting, geometria, custos e duração

SpellData selecionado pelo jogador e a mão/arma; alcance e alvo são do spell Iron's, não atributos da magic gun por si.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

Não disparar novo cast ao observar `RightClickItem` ou comando de cast do Black Arcana; o início é solicitado na chamada host; liquidação posterior é autoridade do host. Testar ambos os slots, side cliente/servidor, sucesso/falha e compatibilidade com overrides de isHeavyGun.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; o pack informa `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Faltam confronto com JAR instalado, contrato host 3.16.4, ordenação dos eventos, datapack/config e QA cliente/servidor. **+0 magias semânticas, certificação estática delimitada no ledger.**

[gun-base]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/MagicGunItem.java#L15-L68
[gun-light]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L60-L105
[gun-heavy]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L106-L142

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** MagicGunItem extends MagicSwordItem, isHeavyGun() default true, getters ativo/passivo default 0; ExampleGunItem consumidor concreto. Handler AcesSpellUtilsServerEvents.onUseItem(PlayerInteractEvent.RightClickItem), SubscribeEvent.
- **Causalidade:** Light aceita ambas as mãos, heavy apenas MAIN_HAND; seleção global de new SpellSelectionManager(player), null/EMPTY retorna sem cancelamento. getLevelFor(selectedLevel,player) no host soma afinidades Curios e publica ModifySpellLevelEvent. Cliente: se casting define CONSUME mas continua; senão retorna sem cancelamento se mana insuficiente/cooldown/unlearned; demais definem CONSUME e continuam. attemptInitiateCast(stack,level,world,player,selectionCastSource,true,slot) uma vez; true CONSUME, false FAIL, depois setCanceled(true). Host 3.16.4 attemptInitiateCast retorna false no cliente, logo sobrescreve CONSUME com FAIL nos ramos que chegam ao método; no servidor casting existente cancela via Utils.serverSideCancelCast e retorna false. Se não casting, avalia canBeCastedBy, checkPreCastConditions, SpellPreCastEvent cancelável; falha retorna false; sucesso inicia MagicData, grava castingItem, callback e packets, true.
- **Parâmetros:** Light slot hand.ordinal()==0 ? MAINHAND : OFFHAND; heavy MAINHAND. CastSource da seleção não necessariamente do item/mão. Getters 0 em base e 200 no ExampleGunItem, apenas tooltip Shift (passivo) > Alt (ativo) > instruções/heavy-light. Host MagicSwordItem recipiente create(spells.size(),true,false), locked; não altera existente. Sem munição/ballistics próprios.
- **Targeting:** Player e ItemStack da mão; seleção de spell global não verifica pertencer ao recipiente da gun. Alvo/range/área/dano/entidade são da spell/host.
- **Custos:** Host canBeCastedBy: adventure config, aprendizado quando required, recasts em scroll proibidos, cooldown para SPELLBOOK/SWORD salvo creative config, mana quando fonte consome e sem recast salvo creative config. Retorno true indica início, não execução/custo final; boolean triggerCooldown é encaminhado true, sem afirmar liquidação nesse método. Não adicionar custo independente.
- **Estado, autoria e integração:** Host é autoridade de casting e recursos; fronteira observável de RightClickItem e attemptInitiateCast, não hook mutador seguro. Não duplicar execução, inclusive cliente/servidor. QA light/heavy/offhand, seleção externa, cast ativo, falha cliente, cancelamento e custo final. NO_MUTATION.
- **Reprodução:** [MagicGunItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/weapons/MagicGunItem.java), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java). Fontes Ace SHA-256 e hash anterior da ficha confrontados com manifesto. Host Iron's 3.16.4 consultado: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/ExtendedSwordItem.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/item/weapons/MagicSwordItem.java ; https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/spells/AbstractSpell.java. Sem inferir equivalência binária ou execução física.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
