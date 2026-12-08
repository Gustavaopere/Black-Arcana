# Reforge Item

**✅ Contrato técnico estático — escopo da fonte release pinada.**

## Identidade e proveniência

Provider apotheosis. ID `apotheosis:reforge_item`, tipo de função de loot registrado em Apoth.LootFunctions. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada diverge (8.8.0). Registro nativo comprovado, uso por datapacks ativos não presumido. [Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e comportamento

`ContextualLootFunction.run(ItemStack,LootContext)` retorna stack original sem GenContext. `ReforgeItemFunction.run(ItemStack,LootContext,GenContext)` obtém `LootCategory.forItem`; NONE retorna stack sem mudança. Caso elegível, sorteia `LootRarity.randomFromHolders` e chama `LootController.createLootItem` no stack fornecido. Não exige ausência de afixos existentes. Reforja data-driven durante loot; não equivale à ação de mesa/sigil.

## Parâmetros, efeitos e consumidores

Codec: condições comuns host e `rarities` opcional, Set vazio por padrão. Holders vinculados, pool vazio usa registry inteiro, ponderação por tier/luck e fallback uniforme de raridade quando o peso total é zero. Controlador limpa afixos anteriores, define raridade, executa regras por categoria e atualiza componentes/nome conforme resultado (incluindo remoção de TOUCHED_BY_MALICE no ramo não vazio); regras de sockets não reduzem capacidade, durabilidade pode mudar. Não promete remoção de gemas nem criação de outro item. Sem chance própria além da seleção e condições da tabela; quantidade e funções subsequentes host. [Conversão global](affix-conversion.md) é distinta: testa afixos vazios e chance.


## Alvos, custos e interoperabilidade

Autoridade de loot do host/provider; não é cast, ataque, aura, projétil ou ritual. Não cobra mana, cooldown ou recurso de mesa; seleção/condições e número de rolls dependem da tabela host. Pontos de intervenção apenas conceituais: pesos, pool, filtros e raridade/pureza; evitar repetir geração. `NO_MUTATION`, fail-closed. Sem API de mutação homologada.

## Validação e limites

Fonte, blobs e cadeia de reprodução no [dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, configuração instalada, QA física ou universo integral certificado.

## Versão declarada 8.8.0 — complemento de fonte

A função de loot mantém fonte e ID; a composição final dos afixos continua dependente da versão e dos dados carregados. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
