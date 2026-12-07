# example_loot_bag — objeto demonstrativo de Ace's Spell Utils 1.2.7.2

**Registry ID:** `aces_spell_utils:example_loot_bag` · **Status:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Implementação e parâmetros específicos

- [Registro em `ExampleItemRegistry`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java) invocado em produção pelo construtor do mod; creative tab separadamente dev-only.
- [Classe concreta `items/example/items/misc/ExampleLootBagItem.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/misc/ExampleLootBagItem.java); consumidor relevante nas bases de Ace/Iron's.
- **Comportamento demonstrado:** `ExampleLootBagItem extends LootBagItem`; loot table `irons_spellbooks:entities/fire_boss`, rarity Cinderous do Iron's, equipamento stack até 8. A classe-base usa loot registry server, cria loot params do jogador e dropa stacks próximos; partículas happy villager se não configurada outra partícula.
- **Targeting / range / duração / custos / tipo de dano / projétil:** `LootBagItem.use` é interação no ItemStack, não cast mágico nem ritual. No modo sobrevivência o código usa `player.getMainHandItem().shrink(1)`, inclusive se interação veio por outra mão.
- **Risco de integração:** Risco source-level de consumir item errado em uso offhand; QA necessária. Não adicionar drops em segundo pipeline de loot.

## Evidência e QA

Revisão `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; instalado anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, source/JAR parity ainda não demonstrada. Iron's na dependência source **3.16.2** e no modpack **3.16.4**, compatibilidade host não comprovada. O Black Arcana não substitui código/contratos do addon; RPG Skill Tree só progressão/gates por contrato verificado. Testar registro e fluxo real em servidor, cliente, item context, recursos, sync e efeitos aplicáveis.

`mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · **+0 magias registradas**.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ExampleLootBagItem extends LootBagItem, aces_spell_utils:example_loot_bag, registro production.
- **Causalidade:** Construtor passa lootTable estático ResourceLocation irons_spellbooks:entities/fire_boss, equipment(8), fireResistant e CinderousRarity. Base use consulta tabela reloadable no servidor, sorteia uma vez com contexto sintético do jogador e dropa resultado; sem partícula específica usa HAPPY_VILLAGER.
- **Parâmetros:** Tabela STOCK host 3.16.4: 1 roll divine_soulshard com killed_by_player; 1 roll entre decrepit_scythe e betrayer_signet com killed_by_player e chance 0.50 sem enchant, 0.55 no nível 1 e +0.05 por nível acima; 2 rolls arcane_essence de 28–45 por roll com enchanted_count_increase looting 2–6; 1 roll cinder_essence 8–16. Não garantir resultados ou nível efetivo de looting; datapack substituível. Partícula 8, raio .55, altura .5, speed .1; som volume/pitch 1.
- **Targeting:** Usuário e sua posição, não fire boss morto de fato. Sem área de dano ou cast.
- **Custos:** !creative reduz mainhand 1 fora da guarda servidor, independente de usedHand. Sem mana/cooldown/refund; risco offhand. Não confundir loot table nominal com entrega efetiva.
- **Estado, autoria e integração:** Reuso de ../systems/loot-bag-helper.md; tabela/rolls são do host, não nova recompensa. Não duplicar loot ou Mastery; NO_MUTATION.
- **Reprodução:** [ExampleLootBagItem.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/misc/ExampleLootBagItem.java). Classe concreta relida no pin Ace e SHA-256 conferido no manifesto; hash da ficha anterior confirmado. Registro production e classes-base certificados reaproveitados. Tabela host stock consultada: https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/resources/data/irons_spellbooks/loot_table/entities/fire_boss.json . Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
