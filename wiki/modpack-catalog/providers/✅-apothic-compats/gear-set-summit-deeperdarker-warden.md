# Gear Set Summit Deeperdarker Warden

Estado: ⚠️ parcial; contrato estático não certificado. NO_MUTATION; hook mutador não verificado; QA físico não testado.

## Identidade e condição

- ID: `apothic_compats:summit/deeperdarker/warden` no registry de gear sets.
- Apothic Compats 0.2.4.2, Minecraft 1.21.1, NeoForge; fonte [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/summit/deeperdarker/warden.json), blob `4b90fd03b75e8d7ce0110fd10f6d49ac9cc787dd`.
- Condições: `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]`.
- Modlist declarada: `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Target declarado; falta comprovar registry dos itens na versão instalada.

## Parâmetros e equipamento

- `type`: `"placebo:gear_set"`
- `boots`: `[{"stack":{"count":1,"id":"deeperdarker:warden_boots"},"weight":10}]`
- `chestplates`: `[{"stack":{"count":1,"id":"deeperdarker:warden_chestplate"},"weight":10}]`
- `helmets`: `[{"stack":{"count":1,"id":"deeperdarker:warden_helmet"},"weight":10}]`
- `leggings`: `[{"stack":{"count":1,"id":"deeperdarker:warden_leggings"},"weight":10}]`
- `mainhands`: `[{"stack":{"count":1,"id":"deeperdarker:warden_sword"},"weight":10},{"stack":{"count":1,"id":"deeperdarker:warden_pickaxe"},"weight":10},{"stack":{"count":1,"id":"deeperdarker:warden_axe"},"weight":10},{"stack":{"count":1,"id":"deeperdarker:warden_shovel"},"weight":10}]`
- `tags`: `["summit_melee"]`
- `weight`: `15`

## Cadeia técnica e limites

Consumidores exatos Placebo 9.9.2 e Apotheosis 8.8.0 em [evidência compartilhada](EVIDENCE-GEAR-SETS-0.2.4.2.md). GearSetRegistry seleciona por predicados de ID/tag e peso efetivo max(0, weight + (int)(luck × quality)), com fallback ao pool quando não há correspondência. BasicBossData.applyGearSet não aplica conjunto sem predicados. GearSet.apply sorteia por slot; lista ausente preserva o equipamento. WeightedItemStack.apply copia o stack; drop_chance omitido (-1) não altera chance. Invader pode substituir o slot garantido e ajustar drop/affix/encantamento; não confundir o perfil com drop garantido ou habilidade própria. Valores acima são dados do perfil, não atributos finais dos itens. Não existe prova de execução física nem igualdade binária SHA-256.

## Interoperabilidade

Somente leitura do ID, condições e parâmetros; não mutar gear registry, loot ou equipamento. Autoridade do host preservada. Pendente comprovação dos targets e composição efetiva; não promover este perfil nem encerrar universo integral por sua mera existência.
