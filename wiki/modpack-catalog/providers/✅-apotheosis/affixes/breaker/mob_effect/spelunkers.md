# Spelunkers

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/mob_effect/spelunkers, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/mob_effect/spelunkers.json; SHA-256 atual bed4eb486ba8b028c644c58bfc17e83cd4d4f309291d25cfc2a3c34609beec20, histórico bed4eb486ba8b028c644c58bfc17e83cd4d4f309291d25cfc2a3c34609beec20; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "mob_effect": "minecraft:speed", "target": "break_self", "type": "apotheosis:mob_effect", "types": ["apotheosis:breaker"], "values": {"apotheosis:epic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.25}, "cooldown": 600, "duration": {"max": 460.0, "min": 300.0, "step": 20.0}}, "apotheosis:mythic": {"amplifier": {"max": 2.0, "min": 0.0, "step": 0.25}, "cooldown": 600, "duration": {"max": 500.0, "min": 340.0, "step": 20.0}}, "apotheosis:rare": {"amplifier": 0.0, "cooldown": 600, "duration": {"max": 400.0, "min": 300.0, "step": 20.0}}, "apotheosis:uncommon": {"amplifier": 0.0, "cooldown": 600, "duration": {"max": 300.0, "min": 200.0, "step": 20.0}}}}.

BREAK_SELF, minecraft:speed, Uncommon–Mythic. AdventureEvents.blockBreak(BreakEvent) prioridade padrão lê mainhand, gemas antes de affixes, AffixInstance.onBlockBreak delega, MobEffectAffix.onBlockBreak (0–23) exige BREAK_SELF e chama applyEffect no jogador. BreakEvent é anterior à remoção, então não garante quebra concluída; listeners posteriores podem cancelar. Duração/amplificador getInt, CD base 600 ticks para todas as raridades; sem stack_on_reapply stock, servidor e CD por receptor+ID, addEffect sem source explícito e cooldown iniciado mesmo se rejeitado. Reusar cadeia de aplicação, merge, persistência active_effects e COOLDOWNS de Nimble/Timekeeping e dossiê atual de armor. SPEED registra MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL .2F*(A+1), leitura viva, toggles podem limitar bônus. Não altera mineração diretamente. Sem dano, mana, AOE, projétil ou desgaste próprio.

Cadeia de produtores, consumidores, condições, fórmulas, persistência e custos no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Afixo não cria cast, fonte de dano, projétil, AOE ou owner independente; custos e cooldown somente quando descritos. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/mob_effect/spelunkers`; codec `apotheosis:mob_effect`; tipo `basic_effect`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [spelunkers.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/mob_effect/spelunkers.json) blob `92407c8c88e30ebd85df90ba3bab6f5bbedb2c7c`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `[]`, filtro bilateral em geração.  Efeito `minecraft:speed`, target `break_self`. Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | D={"min":200,"max":300,"step":20}; A=0; CD=600 | 200/0/600 | 260/0/600 | 300/0/600 | 400/0/600 |
| rare | D={"min":300,"max":400,"step":20}; A=0; CD=600 | 300/0/600 | 360/0/600 | 400/0/600 | 500/0/600 |
| epic | D={"min":300,"max":460,"step":20}; A={"min":0,"max":1,"step":0.25}; CD=600 | 300/0/600 | 380/0/600 | 460/1/600 | 620/2/600 |
| mythic | D={"min":340,"max":500,"step":20}; A={"min":0,"max":2,"step":0.25}; CD=600 | 340/0/600 | 420/1/600 | 500/2/600 | 660/4/600 |

D/A/CD: duração em ticks / amplificador zero-based / cooldown base em ticks; 20 TPS nominal.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) blockBreak(BreakEvent): void prioridade padrão lê mainhand; gemas antes de AffixInstance.onBlockBreak(Player,LevelAccessor,BlockPos,BlockState): void. [MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java) onBlockBreak aplica somente BREAK_SELF, alvo jogador; applyEffect(LivingEntity,LootRarity,float): void retorna no cliente, consulta AbilityCooldowns por alvo+ID, cria MobEffectInstance com duração/amplificador getInt, addEffect sem source explícito, inicia cooldown inclusive se addEffect rejeitado. Stack_on_reapply default false, limite 255 não usado nesse ramo. [AbilityCooldowns.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.java) cooldown efetivo max(1,round(600×(1−CDR))) para base positiva; comparação inclusiva e persistência conforme [Timekeeping](../../armor/attribute/timekeeping.md). Evento anterior à remoção ([ServerPlayerGameMode.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/server/level/ServerPlayerGameMode.java.patch)); não afirmar que quebra necessariamente sucede ou que outro listener não cancela depois. Efeito persistido active_effects, merge/remoção conforme [Nimble](../../armor/mob_effect/nimble.md). [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) SPEED modifica MOVEMENT_SPEED por 0,2×(A+1) ADD_MULTIPLIED_TOTAL; não é bônus fixo de blocos/s nem Haste. Sem alvo externo, dano, projétil, AOE, mana ou desgaste adicional.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
