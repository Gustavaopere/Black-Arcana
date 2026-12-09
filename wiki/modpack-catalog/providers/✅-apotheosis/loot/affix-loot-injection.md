# Affix Loot Injection

**✅ Contrato técnico estático — escopo stock da fonte pinada.**

## Identidade e proveniência

Provider apotheosis. Resource ID `apotheosis:affix_loot_injection`. Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial fixada `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; artefato físico anteriormente identificado por SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71` e SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0; sem nova equivalência binária, execução ou configuração instalada. Registro: modificadores globais NeoForge de loot; resource IDs acima distinguem instância de dados do codec. [Dossiê e blobs](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md).

## Ativação e efeitos

`AffixLootModifier.doApply(ObjectArrayList<ItemStack>,LootContext,GenContext)`. A primeira entrada correspondente ao ID da tabela controla um roll: `minecraft:chests.*` 0,35; demais namespaces `chests.*` 0,30; `twilightforest:structures.*` 0,30 (condicional à existência da tabela). Se a comparação `nextFloat() <= chance` passa, gera um stack adicional. A primeira coincidência encerra a busca mesmo quando o roll falha.

## Parâmetros e condições

Pool stock de entradas vazio: `AffixLootRegistry.getRandomItem` filtra constraints por tier, dimensão, bioma e stages, depois sorteia peso efetivo. Pool explícito não usa o mesmo filtro de constraints; resolve holders e sorteia wrappers, com `.get()` sem fallback de lista vazia. Raridade explícita prevalece sobre raridades da entrada; ambas usam sorteio ponderado e fallback uniforme. `AffixLootEntry.stack()` devolve cópia. O controlador aplica regras e, se resultado não vazio, marca FROM_CHEST=true e acrescenta à lista. Registry sem candidato pode devolver null; essa rota não testa null antes de acessar a entrada. Não inferir falha segura para datapacks malformados.

## Alvos e custos

Uma tabela de loot compatível e um stack candidato; sem custo, mana, dano direto, duração, alvo de combate ou cooldown. O roll é por execução do modificador, não por baú físico ou por jogador exclusivamente.

## Consumidores, estado e interoperabilidade

`AffixLootRegistry`, `AffixLootEntry`, `LootRarity`, `LootController` e componentes AFFIXES, raridade, FROM_CHEST. A marca FROM_CHEST é específica desta rota, não prova que todo item afixado veio de baú. Registro/recarga e lista de loot são autoridade nativa; nenhuma escrita externa autorizada. Pontos conceituais de perks: pesos, chances e regras de elegibilidade; intervenção potencial apenas, não API homologada. Evitar duplicação de rolls, conversões ou drops e preservar authority de loot. `NO_MUTATION` e fail-closed.

## Validação e limites

[Inventário de pools e consumidores stock](../EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md): recursos, pesos e referências de loot tables do provider. Instalação/overrides não presumidos.

[Dossiê](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md) fixa código, recursos, ordem, hashes e parâmetros; `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Contrato estático restrito a regras stock, não confirmação de overrides de terceiros ou QA física.

## Versão declarada 8.8.0 — complemento de fonte

O pool stock de entradas e a rota têm fonte igual; o universo de afixos e os datapacks efetivos podem mudar o resultado. Ver [prova diferencial](../EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática. Diferenças de pool, codecs e sync Placebo delimitadas no dossiê. Não comprova identidade binária instalada ou QA/hook.
