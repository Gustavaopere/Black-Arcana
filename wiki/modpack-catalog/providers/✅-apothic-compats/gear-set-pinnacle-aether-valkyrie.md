# Gear Set Pinnacle Aether Valkyrie

Estado: ⚠️ condicionado; contrato estático não certificado. NO_MUTATION; hook mutador não verificado; QA físico não testado.

## Identidade e condição

- ID: `apothic_compats:pinnacle/aether/valkyrie` no registry de gear sets.
- Apothic Compats 0.2.4.2, Minecraft 1.21.1, NeoForge; fonte [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/pinnacle/aether/valkyrie.json), blob `3eaea3a6ff7bad5b44d21e73a12d187c355cc821`.
- Condições: `[{"type":"neoforge:mod_loaded","modid":"aether"}]`.
- Modlist declarada: `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Target exigido não localizado por nome/JAR; não tratar como conteúdo ativo.

## Parâmetros e equipamento

- `type`: `"placebo:gear_set"`
- `boots`: `[{"stack":{"count":1,"id":"aether:valkyrie_boots"},"weight":10}]`
- `chestplates`: `[{"stack":{"count":1,"id":"aether:valkyrie_chestplate"},"weight":10}]`
- `helmets`: `[{"stack":{"count":1,"id":"aether:valkyrie_helmet"},"weight":10}]`
- `leggings`: `[{"stack":{"count":1,"id":"aether:valkyrie_leggings"},"weight":10}]`
- `mainhands`: `[{"stack":{"count":1,"id":"aether:valkyrie_lance"},"weight":10},{"stack":{"count":1,"id":"aether:valkyrie_axe"},"weight":10},{"stack":{"count":1,"id":"aether:valkyrie_pickaxe"},"weight":10},{"stack":{"count":1,"id":"aether:valkyrie_shovel"},"weight":10}]`
- `offhands`: `[{"stack":{"count":1,"id":"aether:shield_of_repulsion"},"weight":10}]`
- `quality`: `2.5`
- `tags`: `["pinnacle_melee"]`
- `weight`: `5`

## Cadeia técnica e limites

Consumidores exatos Placebo 9.9.2 e Apotheosis 8.8.0 em [evidência compartilhada](EVIDENCE-GEAR-SETS-0.2.4.2.md). GearSetRegistry seleciona por predicados de ID/tag e peso efetivo max(0, weight + (int)(luck × quality)), com fallback ao pool quando não há correspondência. BasicBossData.applyGearSet não aplica conjunto sem predicados. GearSet.apply sorteia por slot; lista ausente preserva o equipamento. WeightedItemStack.apply copia o stack; drop_chance omitido (-1) não altera chance. Invader pode substituir o slot garantido e ajustar drop/affix/encantamento; não confundir o perfil com drop garantido ou habilidade própria. Valores acima são dados do perfil, não atributos finais dos itens. Não existe prova de execução física nem igualdade binária SHA-256.

## Interoperabilidade

Somente leitura do ID, condições e parâmetros; não mutar gear registry, loot ou equipamento. Autoridade do host preservada. Pendente comprovação dos targets e composição efetiva; não promover este perfil nem encerrar universo integral por sua mera existência.
