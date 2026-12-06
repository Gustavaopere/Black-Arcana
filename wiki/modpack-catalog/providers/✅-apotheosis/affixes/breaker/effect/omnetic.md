# Omnetic

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/effect/omnetic, codec apotheosis:omnetic. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/effect/omnetic.json; SHA-256 atual 88093ea6a6ec5f13ae95b9ddb039ddc8667c8780bd407a0dc71d5a1397e030f4, histórico 88093ea6a6ec5f13ae95b9ddb039ddc8667c8780bd407a0dc71d5a1397e030f4; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:breaker"], "definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 5.0, "weight": 25}}, "type": "apotheosis:omnetic", "values": {"apotheosis:epic": {"items": [{"count": 1, "id": "minecraft:diamond_axe"}, {"count": 1, "id": "minecraft:diamond_shovel"}, {"count": 1, "id": "minecraft:diamond_pickaxe"}, {"count": 1, "id": "minecraft:diamond_sword"}, {"count": 1, "id": "minecraft:diamond_hoe"}], "name": "diamond"}, "apotheosis:mythic": {"items": [{"count": 1, "id": "minecraft:netherite_axe"}, {"count": 1, "id": "minecraft:netherite_shovel"}, {"count": 1, "id": "minecraft:netherite_pickaxe"}, {"count": 1, "id": "minecraft:netherite_sword"}, {"count": 1, "id": "minecraft:netherite_hoe"}], "name": "netherite"}, "apotheosis:rare": {"items": [{"count": 1, "id": "minecraft:iron_axe"}, {"count": 1, "id": "minecraft:iron_shovel"}, {"count": 1, "id": "minecraft:iron_pickaxe"}, {"count": 1, "id": "minecraft:iron_sword"}, {"count": 1, "id": "minecraft:iron_hoe"}], "name": "iron"}}}.

Categoria breaker, Rare iron/Epic diamond/Mythic netherite, cada conjunto axe/shovel/pickaxe/sword/hoe count 1; peso 25 qualidade 5; isLevelIndependent=true, excluído de Malice. AdventureEvents.harvest default e speed HIGHEST chamam OmneticAffix antes de OmneticBonus; mainhand não vazia, primeiro afixo do tipo válido, resolve OmneticData pela raridade, sem uso de L. HarvestCheck: qualquer candidata correta para drops promove canHarvest=true, não revoga true existente. BreakSpeed: max(originalSpeed, newSpeed, cada getBaseSpeed). Tool.getMiningSpeed usa primeira regra aplicável com speed, senão default; isCorrectForDrops primeira regra aplicável com correctForDrops, senão false. Candidatas não equipadas nem gastas. Cálculo de velocidade usa atributos e efeitos do jogador, não encantamentos hipotéticos da candidata; posição fallback ZERO não consumida na fórmula. Destructive HIGH multiplica depois. BlockBehaviour.getDestroyProgress consome HarvestCheck e getDigSpeed; ServerPlayerGameMode.destroyBlock usa ferramenta real e rota de harvest, custo e loot nativos. Não é troca de item, duplicação ou garantia de drop.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/effect/omnetic`; codec `apotheosis:omnetic`; tipo `basic_effect`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [omnetic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/effect/omnetic.json) blob `690c11e604fb24d2f92ab8ca39c2076077a83618`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":5,"weight":25}`; exclusividade `[]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | iron: minecraft:iron_axe, minecraft:iron_shovel, minecraft:iron_pickaxe, minecraft:iron_sword, minecraft:iron_hoe | iron | iron | iron | iron |
| epic | diamond: minecraft:diamond_axe, minecraft:diamond_shovel, minecraft:diamond_pickaxe, minecraft:diamond_sword, minecraft:diamond_hoe | diamond | diamond | diamond | diamond |
| mythic | netherite: minecraft:netherite_axe, minecraft:netherite_shovel, minecraft:netherite_pickaxe, minecraft:netherite_sword, minecraft:netherite_hoe | netherite | netherite | netherite | netherite |

Cada conjunto contém cinco ferramentas candidatas, count 1; nível não muda o conjunto.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) harvest(HarvestCheck): void prioridade padrão e speed(BreakSpeed): void HIGHEST chamam OmneticAffix e depois OmneticBonus (gema). [OmneticAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/OmneticAffix.java) harvest/speed selecionam primeiro afixo desse tipo válido na mainhand não vazia; raridade seleciona conjunto, nível não afeta. [OmneticUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/OmneticUtil.java) applyOmneticData(HarvestCheck,OmneticData): void permite harvest se qualquer candidata for correta, sem revogar permissão existente. applyOmneticData(BreakSpeed,OmneticData): void conserva max de originalSpeed, velocidades candidatas e newSpeed. getBaseSpeed inicia na velocidade da ferramenta para o estado; se >1 soma MINING_EFFICIENCY; haste/conduit ×[1+0,2(A+1)] com maior amplificador; fadiga ×0,3/0,09/0,0027/0,00081 (A=0/1/2/≥3); ×BLOCK_BREAK_SPEED; olhos em WATER_TYPE ×SUBMERGED_MINING_SPEED; fora do chão ÷5. Posição ausente vira BlockPos.ZERO, mas não é usada na fórmula mostrada. Não equipa/cria/consome candidatas; desgaste permanece da ferramenta real na quebra. Sem novo dano, custo extra ou cooldown próprio. Destructive atua posteriormente em BreakSpeed HIGH.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
