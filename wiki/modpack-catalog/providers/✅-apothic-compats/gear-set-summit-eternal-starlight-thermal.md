# Gear Set Summit Eternal Starlight Thermal

Estado: ⚠️ condicionado; contrato estático não certificado. NO_MUTATION; hook mutador não verificado; QA físico não testado.

## Identidade e condição

- ID: `apothic_compats:summit/eternal_starlight/thermal` no registry de gear sets.
- Apothic Compats 0.2.4.2, Minecraft 1.21.1, NeoForge; fonte [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/summit/eternal_starlight/thermal.json), blob `7264625bfff187877cf203c9d1a15c5a80075fcf`.
- Condições: `[{"type":"neoforge:mod_loaded","modid":"eternal_starlight"}]`.
- Modlist declarada: `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Target exigido não localizado por nome/JAR; não tratar como conteúdo ativo.

## Parâmetros e equipamento

- `type`: `"placebo:gear_set"`
- `boots`: `[{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_boots"},"weight":10}]`
- `chestplates`: `[{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_chestplate"},"weight":10}]`
- `helmets`: `[{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_helmet"},"weight":10}]`
- `leggings`: `[{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_leggings"},"weight":10}]`
- `mainhands`: `[{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_sword"},"weight":10},{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_axe"},"weight":10},{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_pickaxe"},"weight":10},{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_shovel"},"weight":10},{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_hammer"},"weight":10},{"stack":{"count":1,"id":"eternal_starlight:thermal_springstone_scythe"},"weight":10}]`
- `tags`: `["summit_melee"]`
- `weight`: `5`

## Cadeia técnica e limites

Consumidores exatos Placebo 9.9.2 e Apotheosis 8.8.0 em [evidência compartilhada](EVIDENCE-GEAR-SETS-0.2.4.2.md). GearSetRegistry seleciona por predicados de ID/tag e peso efetivo max(0, weight + (int)(luck × quality)), com fallback ao pool quando não há correspondência. BasicBossData.applyGearSet não aplica conjunto sem predicados. GearSet.apply sorteia por slot; lista ausente preserva o equipamento. WeightedItemStack.apply copia o stack; drop_chance omitido (-1) não altera chance. Invader pode substituir o slot garantido e ajustar drop/affix/encantamento; não confundir o perfil com drop garantido ou habilidade própria. Valores acima são dados do perfil, não atributos finais dos itens. Não existe prova de execução física nem igualdade binária SHA-256.

## Interoperabilidade

Somente leitura do ID, condições e parâmetros; não mutar gear registry, loot ou equipamento. Autoridade do host preservada. Pendente comprovação dos targets e composição efetiva; não promover este perfil nem encerrar universo integral por sua mera existência.
