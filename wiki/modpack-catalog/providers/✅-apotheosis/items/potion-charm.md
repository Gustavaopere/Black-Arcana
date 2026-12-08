# Potion Charm — item/mecânica

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Certificado estático de fonte pinada, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, sem nova equivalência binária. Usar a seção Contrato da versão declarada 8.8.0 ao final e os parâmetros compartilhados nela explicitamente validados; a descrição da 8.9.0 abaixo é histórica. [Reconciliação e consumidores](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**Histórico — contrato técnico estático da 8.9.0, fonte pinada, escopo stock.**

## Identidade e proveniência

Provider apotheosis, registry minecraft:item, resource ID `apotheosis:potion_charm`. [item/PotionCharmItem.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/item/PotionCharmItem.java) — blob `4f98308dc49fb98e5a426387a6953f2514767178`; registro [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java), blob 8d769dc50cccffe83e668564c94b743c0dbbdd35. Minecraft 1.21.1 / NeoForge 21.1.250 de referência / Java 21. Apotheosis-1.21.1-8.9.0.jar SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e, [prova física anterior](../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist e dossiê publicados ainda 8.8.0; não afirmar instalação atual ou paridade binária desta rota.

## Identidade funcional, ativação e targeting

Item único parametrizado por minecraft:potion_contents; não contar cada efeito vanilla/modded como nova habilidade do Apotheosis. StacksTo(1), durability 192, setNoRepair, apotheosis:charm_enabled default false (boolean persistente). Instância default LONG_INVISIBILITY. hasEffect lê iterator de getAllEffects; getEffect usa primeiro efeito, inclusive contents custom; não itera todos. isValidPotion exige exatamente um efeito não instantâneo e ausência do tag apotheosis:potion_charm_blacklist (stock vazio). Esse gate é de crafting/infusão/creative tab, não de inventoryTick para todo stack manipulado.

use(Level,Player,InteractionHand):InteractionResultHolder<ItemStack> alterna CHARM_ENABLED no servidor, retorna success; foil reflete flag. Cliente pode tocar som de XP quando flag antes do uso era false. inventoryTick(ItemStack,Level,Entity,int,boolean):void retorna se sem efeito ou AdventureConfig.charmsInCuriosOnly (default false) e slot != -1. Só ServerPlayer e flag true solicitam efeito; portador é alvo, sem alvo externo, projétil, raio ou AOE. Tag curios:charm inclui opcionalmente potion_charm; slot -1 é convenção esperada pelo contrato, não comprovação de chamada pela versão instalada de Curios.

## Efeito e parâmetros

Se efeito atual ausente ou duração atual estritamente inferior a C, pede nova MobEffectInstance do efeito contido, amplifier idêntico, ambient=false, visible=false. C=210 ticks para tag extended_charm_duration (stock health_boost e night_vision), senão 5. Duração solicitada D=ceil(duração_contida/24.0)+C+R, R=(50 >> amplifier) para Regeneration, senão 0; shift inteiro Java, não potência contínua. Usa efeito atual por tipo, não compara amplifier. Mesmo se addEffect rejeitar, solicita custo de durabilidade 2 para Regeneration, 1 para demais; selecionado usa overload MAINHAND, demais usa ServerLevel/player e callback vazio. Não há cooldown separado do limiar, mana ou charges. 192 e 96 reaplicações nominais respectivamente (sem danos prévios, creative, unbreakable ou modificadores), não duração total garantida; estado nativo de efeito pode impedir/alterar refresh. ItemStack.damage do host exige MAX_DAMAGE e DAMAGE, ausência de UNBREAKABLE; creative isento, consulta EnchantmentHelper, decrementa stack ao atingir limite. Item nega enchants, primary/support e enchantment value 0; dados externos não presumidos.

## Produção e custo

Receita apotheosis:potion_charm (serializer potion_charm_crafting), 6 blaze_powder (BBB / PPP / BBB) e 3 minecraft:potion com PotionContents exatamente iguais e potion holder válido; PotionCharmRecipe.findPotion(CraftingInput):PotionContents rejeita qualquer conteúdo inválido/mismatch, assemble conserva o holder, não custom effects adicionais. Craft normal consome entradas pela mesa nativa. Infusão opcional apotheosis:infusion/potion_charm exige apothic_enchanting carregado: Eterna exatamente 100; Quanta 8.5–13.5; Arcana 32.5–37.5, limites inclusivos de InfusionRecipe.matches. CharmInfusionRecipe.matches rejeita UNBREAKABLE; ingrediente de charmes gerados de potions válidas; assemble copia item, damage 0 e UNBREAKABLE(true). No menu AE 1.6.4 de referência, stack de uma unidade, slot 2 (índice zero), oferta positiva, custo 3 lapis e nível mínimo da oferta (exceto creative); oferta limitada a min(oferta,ceil(eterna requirement)) com piso do requisito 3. XP solicitado por MiscUtil.getExpCostForSlot(L,2)=sum de EnchantmentUtils.getExperienceForLevel(L-i), i=0..2, menos 1; taxa e custo sob autoridade AE/Placebo, não do charm. Revalidação findMatch após solicitação do XP, falha pode retornar antes de consumo lapis. Não afirmar execução do AE no pack.

## Autoria, persistência e interoperabilidade

Componentes persistentes do stack; efeito no portador nativo. Duração, threshold, amplifier, custo de desgaste, tipo, flag e restrição de slot são parâmetros observáveis; PotionCharmItem.inventoryTick/use, isValidPotion, PotionCharmRecipe.assemble, CharmInfusionRecipe.matches/assemble são fronteiras, não API mutadora homologada. Não criar segundo temporizador, nem duplicar o efeito por inventário e Curios. NÃO verificada a configuração efetiva, compat de slot -1 ou aceitação real de addEffect.

## Validação e limites

- [recipe/PotionCharmRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/recipe/PotionCharmRecipe.java) — blob `860d7f161aa9291f514ebb91549e3ee9c20741ec`
- [compat/enchanting/CharmInfusionRecipe.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/compat/enchanting/CharmInfusionRecipe.java) — blob `4dfba82cdf650281cf684987a619369e62231c15`
- [compat/enchanting/ApothicEnchantingCompat.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/compat/enchanting/ApothicEnchantingCompat.java) — blob `7a176720408b7fd4c279439cc75c996e6e17e93f`
- [AdventureConfig.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/AdventureConfig.java) — blob `374372e46c77188ce86dfb0f00201d32f8d89083`

[Dossiê de recipes, consumers host, revisões, inventário e reprodução](../EVIDENCE-8.9.0-ITEM-ACTIONS.md). Reuso de evidência estática, sem nova execução física, sem alegação de igualdade de configs/datapacks ou paridade binária. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Fail-closed.

## Versão declarada 8.8.0 — contrato estático ativo

PotionCharmItem, PotionCharmRecipe, CharmInfusionRecipe, ApothicEnchantingCompat e AdventureConfig invariantes. Registro de item/component/serializer confirmado em Apoth.java 8.8.0. Três tags (extended_charm_duration 05a1dd9a, blacklist a956ec08, curios charm 734bed78) conferidas com mesmos hashes. AE 1.6.2 commit 00fbcf00a2f42701645daf8906e54f67ec65a5dc tem InfusionRecipe 39ff43bf, ApothEnchantmentMenu 7b3796a0 e MiscUtil 213fb957 iguais a AE 1.6.4; Placebo 9.9.2 EnchantmentUtils f9510c23 igual. Custos, duração, gates e fórmula documentados mantidos; chamada Curios e config efetiva não comprovadas.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
