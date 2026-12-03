# Windswept

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/attribute/windswept; codec apotheosis:attribute; tipo stat; categorias apotheosis:bow, apotheosis:trident. Atributo minecraft:generic.movement_speed; ADD_MULTIPLIED_TOTAL. Peso 25, qualidade 0.1; exclusive_set vazio. [windswept.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/attribute/windswept.json); blob Git SHA-1 `7f01db1214d27dbf7a9f2d259da1c81c4af88125`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível, grupo de slot por categoria e modificador por ID conforme dossiê. Mesmo atributo/consumer de [Armor Windswept](../../armor/attribute/windswept.md), mas ID, valores e grupo de slot distintos. MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, base genérica 0.7, jogador 0.1F, faixa [0,1024]. [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getMovementSpeed lê atributo; [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) travel usa velocidade em aceleração/fricção em solo, ramos aéreos/aquáticos próprios. Não é velocidade fixa em blocos/s, draw speed, voo ou projétil. Exemplo isolado m=0.4 base jogador 0.1→0.14. Sem alvo externo.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| uncommon | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| rare | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| epic | {"min":0.15,"max":0.35} | 0.15 | 0.25 | 0.35 | 0.55 |
| mythic | {"min":0.2,"max":0.4} | 0.2 | 0.3 | 0.4 | 0.6 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
