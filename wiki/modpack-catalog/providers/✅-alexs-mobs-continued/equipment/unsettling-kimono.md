# Unsettling Kimono

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:unsettling_kimono`.
- Registro binário: AMItemRegistry.<clinit> @2584–2595; factory $139.
- Classes/declaracões relevantes: Registro de item confirmado; predicados e consumidores ainda não isolados..

## Comportamento e escopo

Dossiê §6.4: pacificação de mobs específicos. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver espécies, condições e exceções; não presumir imunidade universal. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Supressão seletiva de novo alvo

Factory `$139` Code `2c4dea68ccaf61fc5d296a3f6a30b4d23b10c86446b115408ffa334b1c55b713`, equipamento chest. `ServerEvents.onLivingSetTargetEvent(LivingChangeTargetEvent)V` Code `9e49088cfc6e1a03008161ebd2a5bde352774dc5d483093c4f7dcb5b05b6095c` @75–145: Mob para o qual AMCompat.isUndead=true, tipo NÃO na tag AMTagRegistry.IGNORES_KIMONO; candidato ao novo alvo usa item UNSETTLING_KIMONO em CHEST e não é getLastHurtByMob do mob. Cancela evento e retorna. Não remove alvo existente de modo geral nem concede invulnerabilidade. Não há custo ou cooldown próprio nesse ramo. Restam implementação isUndead, conteúdo exato da tag, dispatch do evento, material/atributos.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

## Filtro de tipos exato (07/12/2026)

`data/alexsmobs/tags/entity_type/ignores_kimono.json`, SHA-256 `0a6d46eed2772ed5c684ab60df2c1eaa2ae463ededfc86eccd33a821fbcfcafb`; source `tags/entity_types/ignores_kimono.json`, blob `fa12903eb98aa8806aa4c865edab7b6b045536b6`, 201 bytes UTF-8 LF com newline terminal. `replace=false`; valores `minecraft:wither`, `alexsmobs:murmur`, `alexsmobs:murmur_head`. Correspondência individual do recurso (não do código-fonte integral): origem oficial [Codx-org/AlexsMobsContinued@e0dda181](https://github.com/Codx-org/AlexsMobsContinued/tree/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs), conteúdo UTF-8 recuperado pelo blob e SHA-256 recalculado igual ao `resource_hashes` do publisher 2.1.13 em residual.json (artifact 16015359633, CI 47713944491, ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61; JSON SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd). Caminhos legados source `tags/items` e `tags/entity_types` correspondem aos recursos publisher `tags/item` e `tags/entity_type` somente quando o conteúdo SHA-256 coincide. Config/datapack efetivo não inferido.

O veto de novo alvo documentado exclui esses tipos por default, além do gate AMCompat.isUndead e da exceção lastHurtByMob. Não interpretar como imunidade geral, pacificação universal ou lista efetiva imutável. Restam implementação exata de isUndead, atributos/material e dispatch; a lacuna de conteúdo da tag está resolvida.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.

### Fechamento do predicado undead e atributos declarados
AMCompat.isUndead(LivingEntity)Z Code `f934760cdf1b0ffe5f01b9e2ba007f7770419155a35021d8d7b605dca7ddc5cf`: getType→builtInRegistryHolder→is(EntityTypeTags.UNDEAD). Não é classificação por nome ou classe Java; datapack pode alterar a tag efetiva. Material KIMONO @584–621: fator 8, defesa [3,3,3,3], encantabilidade 15, toughness/knockback 0. ItemModArmor.buildAMModifiers Code `167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18` adiciona +2 ao holder blockReach e +2 entityReach quando presentes, ADD_VALUE no grupo de slot; armadura/toughness ADD_VALUE. Restam binding de holders, aquisição e dispatch host; não converter veto de alvo em imunidade. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.

## Fechamento N2 — evidência causal SHA-exata (07/12/2026)

Estados PARTIAL anteriores são históricos no escopo agora fechado. Não promover hook/QA.

- **identity:** alexsmobs:unsettling_kimono, AMItemRegistry.<clinit> @2584–2595 factory $139 Code 2c4dea68ccaf61fc5d296a3f6a30b4d23b10c86446b115408ffa334b1c55b713, ItemModArmor CHEST/KIMONO.
- **behavior:** ServerEvents.onLivingSetTargetEvent Code 9e49088cfc6e1a03008161ebd2a5bde352774dc5d483093c4f7dcb5b05b6095c @75–145 cancela pedido de novo alvo para Mob undead, não ignores_kimono, candidato com item CHEST e distinto de lastHurtByMob. AMCompat.isUndead f934760cdf1b0ffe5f01b9e2ba007f7770419155a35021d8d7b605dca7ddc5cf testa EntityTypeTags.UNDEAD. Não cancela dano nem garante neutralidade de alvo existente.
- **parameters:** ItemModArmor.buildAMModifiers Code 167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18 @255–317: +2 ADD_VALUE BLOCK_INTERACTION_RANGE e +2 ENTITY_INTERACTION_RANGE se holders presentes, AMPlatform.blockReach 52e5e73c15d3971ee3ed64ef939ce9e7efb87f4bab98190acb05047ed5ce4b44 e entityReach eafae05074b8f5de6566cb435266b964aac402c7015750cc974d621ec8a3da8f retornam exatamente esses Attributes. Grupo CHEST, não alcance efetivo garantido. Material fator8, defesa[3,3,3,3], toughness0, encantabilidade15, knockback0. ItemModArmor ctor efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 × host ArmorItem.Type CHESTPLATE base16, getDurability 64d873df9f8a7c9f229241c6d6a2f1951f528f249abf63c1d6ed7333e29d2ca7 →128 durabilidade declarada; ARMOR +3, toughness0.
- **targeting:** Tag stock ignores_kimono SHA 0a6d46eed2772ed5c684ab60df2c1eaa2ae463ededfc86eccd33a821fbcfcafb: wither, murmur, murmur_head, replace=false. Gate de undead e exceção de agressor conforme ficha. Nenhum AOE, caster, alvo remoto ou timer próprio; datapacks podem mudar as tags.
- **costs:** Reparo declarado tag repairs/kimono SHA 5f0db7a1715b2ee29414f38e46dbc3c591a9e7c1c3ca2ccd873b9e8282018971 contém #minecraft:wool. Aquisição quantitativa não comprovada na coleta focal, não interfere na ação passiva com item já equipado. Sem mana, desgaste por veto ou cooldown próprio; custo de equipamento padrão separado.
- **integration:** Pontos observáveis: evento de mudança de alvo, tags, equipamento e atributos de alcance. Veto é pedido ao evento do host, não garantia de ordem relativa a outros mods nem hook mutador homologado. Não duplicar cancelamento, buffs ou alcance; NO_MUTATION.
- **validation:** CI 47918608043 em 9983081318997e2204aa4949ca704208eb137bb5, jobs 146975207595 e 146975206938 SUCCESS; artifact 16103377590 ZIP SHA-256 bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418, interoperability-followup.json SHA-256 89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b; artifact 16104243280 ZIP 0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce, host-followup.json SHA-256 85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output no HEAD indicado; publisher 2.1.13 e host NeoForge 21.1.250 fixados. Evidências anteriores na ficha preservadas; instalação física atual e config efetiva não inferidas.

### Precisão do callback de atributos
ItemModArmor.getDefaultAttributeModifiers Code ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced @30–59 seleciona buildAMModifiers para KIMONO, memoiza amModifiers e retorna; portanto os modificadores específicos de alcance são realmente produzidos pelo callback nativo.
