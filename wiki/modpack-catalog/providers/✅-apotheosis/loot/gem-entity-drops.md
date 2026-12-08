# Gem Entity Drops

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Aplicar o complemento 8.8.0 ao final; a identidade 8.9.0 é histórica, não a versão declarada.

**✅ Contrato técnico estático — escopo stock da fonte pinada.**

## Identidade e proveniência

Provider apotheosis. Resource ID `apotheosis:gem_entity_drops / apotheosis:gem_entity_drops_from_real_players`. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial fixada `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; artefato físico anteriormente identificado por SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71` e SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0; sem nova equivalência binária, execução ou configuração instalada. Registro: modificadores globais NeoForge de loot; resource IDs acima distinguem instância de dados do codec. [Dossiê e blobs](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e efeitos

`GemLootModifier.doApply(ObjectArrayList<ItemStack>,LootContext,GenContext)`. Dois modificadores stock registrados separadamente e em sequência: 0,005 condicionado a `minecraft:killed_by_player` e a THIS ser Monster; 0,04 condicionado a `apotheosis:killed_by_real_player` e ao mesmo predicado Monster. `MonsterPredicate.matches` verifica `instanceof Monster`; `KilledByRealPlayerCondition.test` exige ATTACKING_ENTITY Player que não seja FakePlayer. Não é teste genérico de entidade hostil, nem somente de último dano. Quando ambos os predicados são satisfeitos, são dois rolls separados, não uma chance única de 4,5%; ambos podem adicionar gema.

## Parâmetros e condições

Mesmo pipeline de pureza, pool, contexto e componentes do [loot de baús](gem-loot-injection.md). Chance codec [0,1], regex `.*`, nenhum pool explícito. O ramo de gema null não adiciona item. A fórmula de pureza e restrições estão no dossiê. O predicado vanilla exige presença do parâmetro de crédito `LootContextParams.LAST_DAMAGE_PLAYER` (ID `minecraft:last_damage_player`); sem esse parâmetro falha. Pode admitir morte indireta creditada a jogador, ao contrário do predicado real-player do provider. A janela temporal de atribuição do host não é fixada pelo provider e não foi inspecionada em bytecode.

## Alvos e custos

THIS do loot deve ser Monster; o atacante real é o ATTACKING_ENTITY, sem FakePlayer. O outro ramo delega à condição vanilla. Não há consumo, mana, duração, projétil, AOE nem cooldown; não aplica dano, apenas recompensa de loot.

## Consumidores, estado e interoperabilidade

`MonsterPredicate`, `KilledByRealPlayerCondition`, `GenContext.findPlayer`, `GemLootModifier`, `GemRegistry`, `Purity.random` e `Gem.toStack`. Sem estado próprio; geração sob autoridade do host/provider. Pontos conceituais de perks: pesos, chances e regras de elegibilidade; intervenção potencial apenas, não API homologada. Evitar duplicação de rolls, conversões ou drops e preservar authority de loot. `NO_MUTATION` e fail-closed.

## Validação e limites

[Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md) fixa código, recursos, ordem, hashes e parâmetros; `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Contrato restrito à condição de presença documentada na API host 1.21.1, sem nova inspeção do binário host ou teste físico.

## Versão declarada 8.8.0 — complemento de fonte

Os dois modificadores stock e a condição de crédito de jogador têm fonte igual; não igualar a distribuição final de gemas. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.

## Fronteira com Knowledge of the Ages — AE 1.6.2 declarado

O [tag stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apothic_enchanting/tags/item/cannot_be_converted_to_xp.json) (blob 57e61441de20828f7ee29b3bef217d7d4656fe24) contribui `apotheosis:gem` para `apothic_enchanting:cannot_be_converted_to_xp`, replace=false. [Ench.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java) (a0e95a9e7ffb909f74bfbe32451509a029fe3f03) define TagKey; [ApothEnchEvents.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java) (8c78f5c4d390ba05ffc06a0cf11d03be12cc87bb), dropsLowest(LivingDropsEvent), prioridade LOWEST, exige vítima não Player, source.getEntity Player e lado servidor. Lê DROPS_TO_XP no weapon item atual; somente se knowledge>0 percorre drops, remove os não pertencentes ao tag e acumula XP em int via compound assignment (conversão por stack). Emite ExperienceOrb na vítima. As gemas que pertencem ao tag são excluídas dessa conversão, sem consumir ou modificar sua quantidade por esse listener. Não garante preservação contra outros listeners/overrides nem prova ordem relativa com Telepathic, também LOWEST. A autoridade da conversão é do AE; o Apotheosis contribui apenas o tag. Não contar novo cast ou perk; preservar a exclusão em futuras conversões de loot. NO_MUTATION / NOT_TESTED.
