# Elusive

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/mob_effect/elusive, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/mob_effect/elusive.json; SHA-256 atual addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978, histórico addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "mob_effect": "minecraft:speed", "stack_on_reapply": true, "stacking_limit": 3, "target": "attack_self", "type": "apotheosis:mob_effect", "types": ["apotheosis:melee_weapon", "apotheosis:trident"], "values": {"apotheosis:epic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.25}, "cooldown": 300, "duration": {"max": 600.0, "min": 200.0, "step": 20.0}}, "apotheosis:mythic": {"amplifier": {"max": 2.0, "min": 0.0, "step": 0.25}, "cooldown": 300, "duration": {"max": 800.0, "min": 200.0, "step": 20.0}}, "apotheosis:rare": {"amplifier": 0.0, "cooldown": 300, "duration": {"max": 600.0, "min": 200.0, "step": 20.0}}, "apotheosis:uncommon": {"amplifier": 0.0, "cooldown": 300, "duration": {"max": 400.0, "min": 200.0, "step": 20.0}}}}.

ATTACK_SELF, minecraft:speed, Uncommon–Mythic, CD300, stacking=true/limite A=3 na reaplicação. Primeira aplicação não usa cap; Mythic L=2 A=4 extrapolado. MobEffects registra MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL .20000000298023224*(A+1), ID minecraft:effect.speed. Mesmo efeito, onEffectUpdated remove/reinstala modificador; A=3 +80% nominal, sujeito a composição/sanitização/toggles Steadfast/Unhurried. Limite não diminui necessariamente efeito existente superior. Sem ataque, alcance, dano, AOE ou projétil próprios.

CD da receptora por ID, servidor; D/A por getInt; reaplicação existente usa D=max(D_atual,D_novo), A=min(limite,A_atual+1+A_novo) quando stacking=true; update nativo pode manter efeito mais forte. Primeira aplicação sem esse cap. Sem source explícito no status. Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/elusive; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [elusive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/elusive.json); blob Git SHA-1 `963d5131cf4edbe94cd793908218d3c6f6d9f163`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito minecraft:speed; target attack_self; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) define MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL 0.2F*(A+1), ID effect.speed. [StatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffect.java) atualiza/remove modificador com o efeito. A=0 → +20%, A=3 → +80% no estágio multiplicativo; não velocidade fixa em blocos/s, alcance ou attack speed. Reaplicação mesmo ID, não modificador independente por arma. Sem dano, projétil ou AOE próprios.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":200,"max":400,"step":20},"amplifier":0,"cooldown":300} | 200/0/300 | 300/0/300 | 400/0/300 | 600/0/300 |
| rare | {"duration":{"min":200,"max":600,"step":20},"amplifier":0,"cooldown":300} | 200/0/300 | 400/0/300 | 600/0/300 | 1000/0/300 |
| epic | {"duration":{"min":200,"max":600,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":300} | 200/0/300 | 400/0/300 | 600/1/300 | 1000/2/300 |
| mythic | {"duration":{"min":200,"max":800,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":300} | 200/0/300 | 500/1/300 | 800/2/300 | 1400/4/300 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
