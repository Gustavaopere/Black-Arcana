# Omnetic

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
