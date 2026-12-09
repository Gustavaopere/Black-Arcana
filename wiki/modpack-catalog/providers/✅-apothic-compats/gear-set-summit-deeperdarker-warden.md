# Gear Set Summit Deeperdarker Warden

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION, hook/QA não verificados.

## Identidade e condição

- ID: `apothic_compats:summit/deeperdarker/warden` no registry de gear sets.
- Apothic Compats 0.2.4.2, Minecraft 1.21.1, NeoForge; fonte [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/summit/deeperdarker/warden.json), blob `4b90fd03b75e8d7ce0110fd10f6d49ac9cc787dd`.
- Condições: `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]`.
- Modlist declarada: `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`. Target declarado e registry confrontado com a versão exata de fonte.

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

Somente leitura do ID, condições e parâmetros; não mutar gear registry, loot ou equipamento. Autoridade do host preservada. Registro do target comprovado em fonte; composição efetiva e universo integral não presumidos.

## Fechamento do contrato de fonte

Deeper and Darker 1.4.1, tag v1.4.1: [registro pinado](https://github.com/KyaniteMods/DeeperAndDarker/blob/f7ba235d078411a1165a8cac184adfe0ccc8cebe/src/main/java/com/kyanite/deeperdarker/content/DDItems.java), blob `a085e2f5d4ea77a961f272d6258fc825ef6c89fd`; gradle.properties da mesma revisão declara mod_version=1.4.1 e MC 1.21.1. 8/8 IDs conferidos (`deeperdarker:warden_boots`, `deeperdarker:warden_chestplate`, `deeperdarker:warden_helmet`, `deeperdarker:warden_leggings`, `deeperdarker:warden_sword`, `deeperdarker:warden_pickaxe`, `deeperdarker:warden_axe`, `deeperdarker:warden_shovel`). Peso do perfil 15, quality default 0, quatro opções mainhand de peso 10 cada (25% condicional após seleção do set); quatro peças de armadura determinísticas e offhand preservado; drop_chance ausente (-1). Sem efeitos/custos/cast próprios; seleção, equipamento e loot são autoridade host, sem garantia de afixo ou dano final. STATIC_TECHNICAL_CATALOG_ONLY, fonte exata e SHA-1 declarado, sem paridade SHA-256/QA físico. Não promover mutação.
