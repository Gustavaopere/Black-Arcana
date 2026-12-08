# Gem Loot Injection

**✅ Contrato técnico estático — escopo stock da fonte pinada.**

## Identidade e proveniência

Provider apotheosis. Resource ID `apotheosis:gem_loot_injection`. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial fixada `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; artefato físico anteriormente identificado por SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71` e SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0; sem nova equivalência binária, execução ou configuração instalada. Registro: modificadores globais NeoForge de loot; resource IDs acima distinguem instância de dados do codec. [Dossiê e blobs](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e efeitos

`GemLootModifier.doApply(ObjectArrayList<ItemStack>,LootContext,GenContext)`. Por execução, primeira entrada de tabela correspondente: `minecraft:chests.*` 0,25; demais namespaces `chests.*` 0,20; `twilightforest:structures.*` 0,20 condicional. `nextFloat() <= chance`. Sorteia pureza primeiro e gema depois. No stock não há pools explícitos. Se a gema escolhida for null, registra erro e continua para possíveis entradas posteriores; caso contrário adiciona um stack de gema e encerra.

## Parâmetros e condições

`Purity.random` usa seis graus e pesos por tier (tabela no dossiê), fallback uniforme do pool se todos os pesos efetivos forem zero; `GemRegistry.getRandomItem` aplica constraints e retorna null quando não há peso positivo. Pool explícito de gems usa holders vinculados e sorteio direto sem fallback de lista vazia, sem filtro de constraints do registry global. `Gem.toStack(Purity)` cria stack `apotheosis:gem`, armazena holder GEM e PUREZA = máximo da pureza sorteada e do mínimo da gema. Não confundir pureza sorteada e armazenada.

## Alvos e custos

Uma tabela compatível, contexto com jogador, uma gema por roll aceito com seleção válida. Sem custo, cooldown, mana, alvo de entidade, dano direto ou efeito aplicado ao jogador; bônus posterior depende do socket e consumidor da gema.

## Consumidores, estado e interoperabilidade

`GemLootModifier`, `PurityWeightsRegistry`, `TieredDynamicRegistry`, `GemRegistry`, `Gem.toStack`, `GemItem.setGem/setPurity`. Dados e componentes persistem no item, loot pertence ao provider/host. Sem estado persistente próprio do modificador. Pontos conceituais de perks: pesos, chances e regras de elegibilidade; intervenção potencial apenas, não API homologada. Evitar duplicação de rolls, conversões ou drops e preservar authority de loot. `NO_MUTATION` e fail-closed.

## Validação e limites

[Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md) fixa código, recursos, ordem, hashes e parâmetros; `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Contrato estático restrito a regras stock, não confirmação de overrides de terceiros ou QA física.

## Versão declarada 8.8.0 — complemento de fonte

O modificador, pesos de pureza e registro têm fonte igual; Lunar/Mageslayer e dados carregados podem mudar a recompensa. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
