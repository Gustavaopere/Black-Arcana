# Arcane Anvil · validação de inscrição

**Sistema compartilhado · chave documental** · `apprenticecodex:arcane_anvil`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Na bigorna arcana de Iron’s, o Codex restringe a inscrição no item e pode substituir o resultado apresentado.

## Ativação e consumidores

A injeção de `ArcaneAnvilMenuMixin` no retorno de `createResult()V` lê as entradas 0 (base) e 1 (modificador). `SpellGunSpellValidator.isUnsupportedArcaneAnvilSpell` reconhece `ArcaneAnvilScrollImbueBlockItem` e `ArcaneAnvilImbueBlockItem`. Ambos recusam `Scroll` nesse teste. Para `RestrictedSpellImbuableItem` e pergaminho, lê `ISpellContainer.get` e somente `getSpellAtIndex(0)`. Quando a magia não é vazia e `canImbueSpell` falha, esvazia a saída 0. Falta de contêiner ou magia vazia não assegura um resultado.

## Parâmetros e custos

Dois ramos de normalização após a validação. `normalizeRestrictedSpellImbueResult` exige magia válida e resultado anterior não vazio antes de chamar `createArcaneAnvilImbueResult`. Para `SpellSlotUpgradeableItem` e `SpellSlotUpgradeItem`, `normalizeSpellSlotUpgradeResult` pede `createSpellSlotUpgradeResult` e substitui a saída quando a nova stack for não vazia. Este ramo não testa a existência de resultado anterior. Capacidade, nível e espécie admitidos dependem do item. Não há mana, alvo de combate, recarga ou custo de XP imposto pela injeção.

## Autoria e ciclo de vida

As stacks vêm do menu do host. A construção da saída não confirma uso dos ingredientes e a prévia pode ser recalculada. Preservar os componentes da stack produzida pela rotina nativa. A bigorna comum tem [regra própria](anvil-merge.md).

## Contrato de integração

Para uma perk de inscrição, observar o tipo da base, o primeiro slot e a retirada confirmada pelo servidor. A injeção do provider não é uma API de escrita. Não conceder Mastery pela prévia ou simulação do JEI. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ArcaneAnvilMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/ArcaneAnvilMenuMixin.java) · `2475c923f5e47fc3` · [SpellGunSpellValidator](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellGunSpellValidator.java) · `3e775cb078cc793b` · [RestrictedSpellImbuableItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/RestrictedSpellImbuableItem.java) · `5da1b4fe69d8c5d3` · [SpellSlotUpgradeableItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/SpellSlotUpgradeableItem.java) · `d196dff08aff2441`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.mixin.ArcaneAnvilMenuMixin`

**NÃO VERIFICADO em jogo.** Testar pergaminho vazio, magia negada, resultado anterior ausente e limite de slots. Comparar o resultado real após reconexão com o exibido no cliente.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
