# Affix Conversion

**✅ Contrato técnico estático — escopo stock da fonte pinada.**

## Identidade e proveniência

Provider apotheosis. Resource ID `apotheosis:affix_conversion`. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial fixada `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; artefato físico anteriormente identificado por SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71` e SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0; sem nova equivalência binária, execução ou configuração instalada. Registro: modificadores globais NeoForge de loot; resource IDs acima distinguem instância de dados do codec. [Dossiê e blobs](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e efeitos

`AffixConvertLootModifier.doApply(ObjectArrayList<ItemStack>,LootContext,GenContext)`. Primeira entrada cujo regex coincide com ID da loot table; exclusão `.*blocks.*` com chance 0 interrompe o processamento. Demais tabelas usam 0,35 por stack, desde que a categoria seja diferente de NONE e o conjunto de afixos esteja vazio. Comparação de sorteio `nextFloat() <= chance`. A chance não é por unidade de um stack, nem por morte. O stack existente é modificado in-place; não adiciona um segundo item.

## Parâmetros e condições

Raridade sorteada do pool explícito de holders (vazio no stock: registry inteiro), ponderada por tier/luck com fallback uniforme se o peso total for zero. O codec restringe chance a [0,1]. `LootController.createLootItem` redefine AFFIXES e raridade, executa as regras por categoria; se o conjunto final não está vazio, gera nome e remove TOUCHED_BY_MALICE. A regra de sockets não reduz capacidade; durabilidade pode ser sobrescrita. A existência de um roll aceito não garante número não zero de afixos.

## Alvos e custos

Loot table e stacks existentes, sem alvo de entidade, AOE, duração, dano imediato ou custo de ativação. O contexto exige jogador resolvido pela ordem documentada no dossiê. Não confundir loot convertido com recompensa adicional.

## Consumidores, estado e interoperabilidade

`AffixConvertLootModifier`, `LootPatternMatcher.matches`, `LootCategory.forItem`, `LootRarity.randomFromHolders`, `LootController.createLootItem` e `LootRule.execute`. Modifica componentes persistentes do stack, sob autoridade da geração de loot do servidor. Nenhum cooldown ou estado persistente próprio do modificador. Pontos conceituais de perks: pesos, chances e regras de elegibilidade; intervenção potencial apenas, não API homologada. Evitar duplicação de rolls, conversões ou drops e preservar authority de loot. `NO_MUTATION` e fail-closed.

## Validação e limites

[Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md) fixa código, recursos, ordem, hashes e parâmetros; `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Contrato estático restrito a regras stock, não confirmação de overrides de terceiros ou QA física.

## Versão declarada 8.8.0 — complemento de fonte

O codec de conversão e a ordem global têm fonte igual; os afixos disponíveis diferem entre releases. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
