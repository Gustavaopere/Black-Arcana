# Weakening

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/mob_effect/weakening, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/mob_effect/weakening.json; SHA-256 atual 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85, histórico 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "mob_effect": "minecraft:weakness", "target": "attack_target", "type": "apotheosis:mob_effect", "types": ["apotheosis:melee_weapon", "apotheosis:trident"], "values": {"apotheosis:epic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.25}, "cooldown": 300, "duration": {"max": 180.0, "min": 80.0, "step": 20.0}}, "apotheosis:mythic": {"amplifier": {"max": 2.0, "min": 0.0, "step": 0.125}, "cooldown": 300, "duration": {"max": 200.0, "min": 80.0, "step": 20.0}}, "apotheosis:rare": {"amplifier": 0.0, "cooldown": 300, "duration": {"max": 160.0, "min": 80.0, "step": 20.0}}, "apotheosis:uncommon": {"amplifier": 0.0, "cooldown": 300, "duration": {"max": 140.0, "min": 80.0, "step": 20.0}}}}.

ATTACK_TARGET, minecraft:weakness, Uncommon–Mythic, CD300; stacking=false default, limite255 não utilizado. addEffect/merge nativo, não força substituir efeito mais forte. MobEffects registra ATTACK_DAMAGE ADD_VALUE -4*(A+1), ID minecraft:effect.weakness; A=0 ->-4, A=3 ->-16 antes de multiplicadores/sanitizeValue. Consumidores Player.attack/Mob.doHurtTarget do dossiê de atributos; não redução plana de dano final, todo projétil ou feitiço. Sem dano/AOE/projétil próprio. CD iniciado mesmo se addEffect rejeita.

CD da receptora por ID, servidor; D/A por getInt; reaplicação existente usa D=max(D_atual,D_novo), A=min(limite,A_atual+1+A_novo) quando stacking=true; update nativo pode manter efeito mais forte. Primeira aplicação sem esse cap. Sem source explícito no status. Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/weakening; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [weakening.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/weakening.json); blob Git SHA-1 `4c96e10eb414c7cb5f1589b4d98a2c09db4d120d`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito minecraft:weakness; target attack_target; stack_on_reapply=false; stacking_limit=255 (default, não utilizado no ramo não stacking). Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) ATTACK_DAMAGE ADD_VALUE -4*(A+1), mesmo ID de efeito/modificador; limites e consumidor nativo do atributo permanecem. A=0 → -4 pontos de atributo, não redução plana de todo dano mágico/indireto. Sem stacking explícito: addEffect/merge nativo não força substituição de efeito mais forte. Sem dano direto, projétil ou AOE próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":80,"max":140,"step":20},"amplifier":0,"cooldown":300} | 80/0/300 | 120/0/300 | 140/0/300 | 200/0/300 |
| rare | {"duration":{"min":80,"max":160,"step":20},"amplifier":0,"cooldown":300} | 80/0/300 | 120/0/300 | 160/0/300 | 240/0/300 |
| epic | {"duration":{"min":80,"max":180,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":300} | 80/0/300 | 140/0/300 | 180/1/300 | 280/2/300 |
| mythic | {"duration":{"min":80,"max":200,"step":20},"amplifier":{"min":0,"max":2,"step":0.125},"cooldown":300} | 80/0/300 | 140/1/300 | 200/2/300 | 320/4/300 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
