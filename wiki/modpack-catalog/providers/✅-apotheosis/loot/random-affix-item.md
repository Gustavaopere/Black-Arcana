# Random Affix Item

**✅ Contrato técnico estático — escopo da fonte release pinada.**

## Identidade e proveniência

Provider apotheosis. ID `apotheosis:random_affix_item`, tipo de entrada de loot pool registrado em Apoth.LootPoolEntries. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada diverge (8.8.0). Registro nativo comprovado, uso por datapacks ativos não presumido. [Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e comportamento

`ContextualLootPoolEntry.createItemStack(Consumer<ItemStack>,LootContext)` obtém GenContext; sem jogador resolvido não gera stack. `AffixLootPoolEntry.createItemStack(Consumer<ItemStack>,LootContext,GenContext)` valida/loga holders na primeira execução (flag transient) e chama `LootController.createAffixItemFromPools`; só entrega ao consumer stack não vazio. É entrada explícita de loot table, independente da injeção global.

## Parâmetros e consumidores

Codec: conjuntos opcionais `rarities` e `entries`, ambos vazios por padrão, mais campos singleton host (weight, quality, conditions, functions). Com entries vazio, sorteia raridade dos holders (vazio significa registry), depois busca entrada global com constraints; ausência de candidato gera EMPTY. Com entries não vazio, resolve holders vinculados, filtra pelos candidatos selecionados e usa seleção ponderada sem reaplicar o filtro global de constraints nesse overload. Ausência de candidato gera EMPTY. Rarities explícitas prevalecem; se vazias no ramo explícito usa raridades da entrada. Peso efetivo e fallback de raridade conforme dossiê. `AffixLootEntry.stack()` copia o template; `LootController.createLootItem` aplica regras de raridade e componentes. Não presumir marca FROM_CHEST da injeção global, nem chance fixa independente do loot pool.


## Alvos, custos e interoperabilidade

Autoridade de loot do host/provider; não é cast, ataque, aura, projétil ou ritual. Não cobra mana, cooldown ou recurso de mesa; seleção/condições e número de rolls dependem da tabela host. Pontos de intervenção apenas conceituais: pesos, pool, filtros e raridade/pureza; evitar repetir geração. `NO_MUTATION`, fail-closed. Sem API de mutação homologada.

## Validação e limites

[Inventário de pools e consumidores stock](../EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md): recursos, pesos e referências de loot tables do provider. Instalação/overrides não presumidos.

Fonte, blobs e cadeia de reprodução no [dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, configuração instalada, QA física ou universo integral certificado.

## Versão declarada 8.8.0 — complemento de fonte

A entrada e o pool stock mantêm fonte; as regras/afixos selecionáveis não são automaticamente equivalentes. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
