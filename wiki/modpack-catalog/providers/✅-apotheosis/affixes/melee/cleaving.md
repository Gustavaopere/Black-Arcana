# Cleaving

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/cleaving; tipo apotheosis:cleaving; slot ability; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [cleaving.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/cleaving.json); blob Git SHA-1 `38e8cac4d2117d422cb6c7906679e09fde3b496e`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[CleavingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/CleavingAffix.java) aceita LootCategory.isMelee() (melee_weapon/trident; [LootCategory.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootCategory.java)). Servidor, getLocalAtkStrength(user)>=0.98 e guarda estática cleaving falsa. Guarda true antes do RNG, false no retorno normal (não finally); nextFloat < chance e user Player. Consulta Level.getEntities(target,AABB(target.blockPosition()).inflate(6),CleavingAffix.cleavePredicate): caixa de bloco expandida 6 por eixo, não esfera; exclui alvo original pelo argumento, user, entidades não vivas e não LivingEntity. Animal somente se original Animal, aldeão somente se original AbstractVillager; se original Enemy exige Enemy; jogadores apenas se AdventureConfig.cleaveHitsPlayers (default false, "Cleave Players" servidor). Sem ordenação por distância, LOS ou filtro de equipe adicional. Até getInt(targets) candidatos: attackStrengthTicker=300, player.attack(e), decrementa contador por tentativa, não sucesso. Dano, crítico, defesa, cancelamento, desgaste, sweep e efeitos são nativos, não cópia fixa do dano original. Guarda apenas Cleaving; outros callbacks podem ocorrer. Sem cooldown, mana ou projétil próprios; custos de ataques nativos permanecem.

## Parâmetros por raridade

Chance / máximo de tentativas.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"chance":{"min":0.3,"max":0.5,"step":0.05},"targets":{"min":2,"max":5,"step":1}} | 30%/2 | 40%/4 | 50%/5 | 70%/8 |
| mythic | {"chance":{"min":0.4,"max":0.6,"step":0.05},"targets":{"min":3,"max":6,"step":1}} | 40%/3 | 50%/5 | 60%/6 | 80%/9 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
