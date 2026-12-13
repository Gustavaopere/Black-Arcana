# Amplificador · SoulstainedSteel

**Equipamento mágico de mão secundária** · `apprenticecodex:soulstained_steel_spell_amplifier`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Concede `lodestone:magic_proficiency` +0,15 da base e `malum:soul_ward_capacity` +3 aditivo. A resolução é condicional a cada atributo disponível. A potência do feitiço efetivamente lançado depende ainda dos atributos e do consumidor de Iron’s.

## Ativação e consumidores

`SoulstainedSteelSpellAmplifier` deriva de `AbstractSpellAmplifierItem` e `AbstractOffhandMagicItem`. O construtor configura a pilha unitária. `getDefaultAttributeModifiers` e `buildOffhandModifiers` aplicam os bônus em OFFHAND. Bônus dependentes do equipamento e encantamentos são combinados por atributo, operação e slot quando compatíveis.

`OffhandMagicItemCastEvent.onRightClickItem` intercepta RightClickItem em HIGH quando a interação é MAIN_HAND, o amplificador ocupa a outra mão e `hasMainHandRightClickBehavior` não reserva o clique. `tryCastOffhandSpell` verifica contêiner e seleção de `SpellSelectionManager`. Sem magia não toma a ação. Chama `getLevelFor` e `attemptInitiateCast` na pilha secundária com a fonte da seleção e marcador OFFHAND. Cancela o evento com CONSUME no êxito e FAIL na recusa. A seleção do gerenciador é decisiva.

## Parâmetros e custos

Encantabilidade 16. O caminho sem preset inicializa um slot de magia se a pilha ainda não tem contêiner. Multiplicadores de base usam ADD_MULTIPLIED_BASE e parcelas aditivas usam ADD_VALUE. As reduções são atributos, sem promessa de redução linear no consumidor. Dano, alvo, alcance, projéteis, custo de mana e cooldown próprios do bônus são N/A. O lançamento usa o contrato da magia selecionada.

## Autoria e ciclo de vida

O contêiner permanece na pilha. O jogador é o conjurador e recebe os modificadores enquanto equipado. A interação pode ser prevista no cliente. Só contar conclusão aceita pelo servidor. A troca de mão pode retirar os bônus sem apagar a magia.

## Contrato de integração

O atributo e o evento são superfícies reais. Uma perk poderia considerar o slot e a operação ao observar o cast aceito, sem somar tooltip e atributo ou creditar o clique recusado. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SoulstainedSteelSpellAmplifier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/offhand/SoulstainedSteelSpellAmplifier.java) · `8a317749b8436b7b` · [AbstractOffhandMagicItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/offhand/AbstractOffhandMagicItem.java) · `ca278273ddbaf0fb` · [OffhandMagicItemCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/offhand/OffhandMagicItemCastEvent.java) · `57742d2d8579f684`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.offhand.SoulstainedSteelSpellAmplifier`

**NÃO VERIFICADO em jogo.** Comparar equipado e desequipado, prioridade da mão principal, seleção vazia, mana insuficiente e recarga ativa.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
