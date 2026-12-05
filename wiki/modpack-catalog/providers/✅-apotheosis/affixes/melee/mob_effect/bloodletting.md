# Bloodletting

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/mob_effect/bloodletting, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/mob_effect/bloodletting.json; SHA-256 atual 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa, histórico 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "mob_effect": "apothic_attributes:bleeding", "stack_on_reapply": true, "stacking_limit": 3, "target": "attack_target", "type": "apotheosis:mob_effect", "types": ["apotheosis:melee_weapon", "apotheosis:trident"], "values": {"apotheosis:epic": {"amplifier": 0.0, "cooldown": 80, "duration": {"max": 120.0, "min": 100.0, "step": 20.0}}, "apotheosis:mythic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.125}, "cooldown": 80, "duration": {"max": 120.0, "min": 100.0, "step": 20.0}}, "apotheosis:rare": {"amplifier": 0.0, "cooldown": 80, "duration": {"max": 120.0, "min": 100.0, "step": 20.0}}, "apotheosis:uncommon": {"amplifier": 0.0, "cooldown": 80, "duration": 100.0}}}.

ATTACK_TARGET, apothic_attributes:bleeding, Uncommon–Mythic, CD base80 ticks, stacking=true/limite A=3 (nível IV). AA BleedingEffect.shouldApplyEffectTickThisTick(n,A) n%40==0; host MobEffectInstance.tick fornece duração restante se finita, tickCount se infinita, antes de decrementar. applyEffectTick (0–27) solicita hurt(bleeding,1+A), ignora retorno e retorna true; fonte via getLastAttacker (host getLastHurtByMob) atual da vítima, pode mudar/ser nula, não caster persistido. Tipo exhaustion .1/scaling never, stock bypasses_armor; demais mitigações/i-frames permanecem. D finita positiva sem refresh e A constante -> floor(D/40) tentativas, dano bruto nominal (1+A)*floor(D/40), refresh altera fase/amplificador. Exemplo D=120,A=3 ->3 pedidos de 4 HP, não 12 HP garantidos. Sem AOE/projétil.

CD da receptora por ID, servidor; D/A por getInt; reaplicação existente usa D=max(D_atual,D_novo), A=min(limite,A_atual+1+A_novo) quando stacking=true; update nativo pode manter efeito mais forte. Primeira aplicação sem esse cap. Sem source explícito no status. Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/bloodletting; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [bloodletting.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/bloodletting.json); blob Git SHA-1 `2a28503d4d7d53fb4e8984f1e88ba55681acec42`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito apothic_attributes:bleeding; target attack_target; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [BleedingEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/BleedingEffect.java) applyEffectTick(LivingEntity,int):boolean quando duração restante %40==0 solicita hurt com 1+A pontos HP; D finita sem refresh produz floor(D/40) tentativas. Fonte apothic_attributes:bleeding usa getLastAttacker() atual da vítima (pode mudar ou ser nulo), não caster inicial persistido. [bleeding.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/apothic_attributes/damage_type/bleeding.json) exhaustion 0.1, scaling never; [bypasses_armor.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json) inclui tipo. Não implica bypass de toda mitigação/invulnerabilidade. Dano solicitado não é HP efetivamente perdido. Sem AOE/projétil próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":100,"amplifier":0,"cooldown":80} | 100/0/80 | 100/0/80 | 100/0/80 | 100/0/80 |
| rare | {"duration":{"min":100,"max":120,"step":20},"amplifier":0,"cooldown":80} | 100/0/80 | 120/0/80 | 120/0/80 | 140/0/80 |
| epic | {"duration":{"min":100,"max":120,"step":20},"amplifier":0,"cooldown":80} | 100/0/80 | 120/0/80 | 120/0/80 | 140/0/80 |
| mythic | {"duration":{"min":100,"max":120,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":80} | 100/0/80 | 120/0/80 | 120/1/80 | 140/2/80 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
