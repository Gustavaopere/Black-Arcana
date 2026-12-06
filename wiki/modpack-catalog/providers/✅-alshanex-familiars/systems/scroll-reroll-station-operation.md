# Scroll Reroll Station Operation

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade, produtor e parâmetros observados

Identidade stock `alshanex_familiars:scroll_reroll_station`: ItemRegistry.<clinit> @1295–1306, class SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, code SHA-256 `91f1269174b4fdd9e47f0c159660ea52b687520625b4a3ac09c2ec3721b9c0c4`. A criação por altar já tem [contrato separado](../rituals/scroll-reroll-station.md); a operação posterior é objeto independente. Inventário do publisher confirma block/ScrollRerollStationBlock, block/entity/ScrollRerollStationBlockEntity e nested Phase, Status, Storage, util/reroll/ArchmageRerollHelper, RerollStationActions, SpellFilter, network/ServerboundRerollAssignPacket e ServerboundRerollFilterPacket. Tag stock data/alshanex_familiars/tags/irons_spellbooks/spells/archmage_cannot_reroll.json, SHA-256 `8e3500850dc06738085bc32a28367a66884b415b04cad6ad3e2e9e9d2e75cd6a`, replace false, values vazio; não equivale a permitir todos os spells (outros datapacks/gates). Pendentes cadeia do bloco/BE, filtros efetivos, custos, persistência, atribuição de Archmage, probabilidade, transformação de scroll e autoridade de packets. Não inferir operação pela receita, nome ou GUI.

## Limites e validação

[Publisher 5.1](../PUBLISHER-5.1-INVENTORY.md) · [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), saída ALSHANEX_51_NEXT/RESOURCE e inventário de classes. Sem hook mutador, NO_MUTATION, fail-closed; QA físico não testado. Manter parcial até resolver consumidores e condições indicados.
