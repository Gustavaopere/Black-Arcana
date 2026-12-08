# Random Gem

**✅ Contrato técnico estático — escopo da fonte release pinada.**

## Identidade e proveniência

Provider apotheosis. ID `apotheosis:random_gem`, tipo de entrada de loot pool registrado em Apoth.LootPoolEntries. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada diverge (8.8.0). Registro nativo comprovado, uso por datapacks ativos não presumido. [Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e comportamento

`ContextualLootPoolEntry.createItemStack(Consumer<ItemStack>,LootContext)` exige GenContext resolvido; sem contexto não entrega stack. `GemLootPoolEntry.createItemStack(Consumer<ItemStack>,LootContext,GenContext)` verifica/loga holders na primeira execução (flag transient), sorteia gema, sorteia pureza e entrega `gem.toStack(purity)` ao consumer. Não é o modificador global de loot.

## Parâmetros e consumidores

Codec: `purities` e `gems` opcionais, conjuntos vazios por padrão, mais campos singleton host (weight, quality, conditions, functions). Se gems explícito não vazio, usa `GemRegistry.getRandomItemFromHolders`: holders não vinculados excluídos; conjunto resolvido vazio vira registry inteiro; seleção ponderada com fallback uniforme de peso total zero e sem filtro global de constraints nessa rota. Se gems originalmente vazio, `GemRegistry.getRandomItem` aplica constraints e pode retornar null; a implementação da entrada não tem guarda null antes de `toStack`, não prometer saída segura se nenhum candidato existir. Pureza pelo pool de `Purity.random`, fallback uniforme e clamp ao mínimo da gema no stack; componentes GEM/PUREZA. Ver tabela stock no dossiê. Uma entrega por execução válida, rolls controlados pelo host.


## Alvos, custos e interoperabilidade

Autoridade de loot do host/provider; não é cast, ataque, aura, projétil ou ritual. Não cobra mana, cooldown ou recurso de mesa; seleção/condições e número de rolls dependem da tabela host. Pontos de intervenção apenas conceituais: pesos, pool, filtros e raridade/pureza; evitar repetir geração. `NO_MUTATION`, fail-closed. Sem API de mutação homologada.

## Validação e limites

[Inventário de pools e consumidores stock](../EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md): recursos, pesos e referências de loot tables do provider. Instalação/overrides não presumidos.

Fonte, blobs e cadeia de reprodução no [dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, configuração instalada, QA física ou universo integral certificado.

## Versão declarada 8.8.0 — complemento de fonte

A entrada, pesos stock e registro mantêm fonte; dois JSONs de gemas diferem entre releases. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
