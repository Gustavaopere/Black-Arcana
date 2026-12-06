# Caustic

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/mob_effect/caustic, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/mob_effect/caustic.json; SHA-256 atual 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449, histórico 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449; JSON semanticamente igual. Definição stock: {"definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "mob_effect": "apothic_attributes:sundering", "stack_on_reapply": true, "stacking_limit": 3, "target": "attack_target", "type": "apotheosis:mob_effect", "types": ["apotheosis:melee_weapon", "apotheosis:trident"], "values": {"apotheosis:epic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.125}, "cooldown": 60, "duration": {"max": 200.0, "min": 100.0, "step": 20.0}}, "apotheosis:mythic": {"amplifier": {"max": 1.0, "min": 0.0, "step": 0.25}, "cooldown": 60, "duration": {"max": 400.0, "min": 200.0, "step": 20.0}}, "apotheosis:rare": {"amplifier": 0.0, "cooldown": 60, "duration": {"max": 180.0, "min": 100.0, "step": 20.0}}}}.

ATTACK_TARGET, apothic_attributes:sundering, Rare–Mythic, CD60, stacking=true/limite A=3. SunderingEffect só construtor, sem tick de dano. AA LivingEntityMixin redireciona hasEffect para true, getAmplifier(null)=-1 e Math.max(FF)F em getDamageAfterMagicAbsorb. Host pula etapa se BYPASSES_EFFECTS/RESISTANCE. R=-1 sem Resistance, D entrada após armadura, A sundering: bruto D*(1-.2*(R+1))+.2*D*(A+1) se Sundering ativo, max(bruto,0). Redirect grava DamageContainer.newDamage se bruto>=valor corrente, host registra redução MOB_EFFECTS se positiva. D=10, sem Resistance, A=3 ->18 HP nessa etapa; Resistance II e Sundering II se anulam nominalmente. Proteção/absorção/eventos seguintes permanecem, sem dano separado. Pós-ataque não retroage ao dano originador.

CD da receptora por ID, servidor; D/A por getInt; reaplicação existente usa D=max(D_atual,D_novo), A=min(limite,A_atual+1+A_novo) quando stacking=true; update nativo pode manter efeito mais forte. Primeira aplicação sem esse cap. Sem source explícito no status. Produtores, consumidores, condições, fórmulas, autoria, estado, targeting e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-POSTATTACK-LOOT-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast ou mana próprios; cooldown e efeitos conforme acima, custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/caustic; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [caustic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/caustic.json); blob Git SHA-1 `6acbd7bb1df7447dfe14888bab91dafa5bea2db5`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito apothic_attributes:sundering; target attack_target; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [SunderingEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.java) não tem dano periódico próprio. [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java) em getDamageAfterMagicAbsorb(DamageSource,float):float redireciona hasEffect/amplifier ausente (R=-1 sem resistência). No caminho sem bypass de efeitos/resistência, valor bruto D*(1-0.2*(R+1)) recebe D*0.2*(A+1); redirecionamento Math.max atualiza damage container se valor >= newDamage e retorna max(valor,0). [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) registra redução MOB_EFFECTS quando aplicável; proteção de encantamento, absorção e eventos posteriores permanecem. D entrada após armadura, não dano final. Não é aumento universal de HP perdido. Sem dano direto, AOE ou projétil próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| rare | {"duration":{"min":100,"max":180,"step":20},"amplifier":0,"cooldown":60} | 100/0/60 | 140/0/60 | 180/0/60 | 260/0/60 |
| epic | {"duration":{"min":100,"max":200,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":60} | 100/0/60 | 160/0/60 | 200/1/60 | 300/2/60 |
| mythic | {"duration":{"min":200,"max":400,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":60} | 200/0/60 | 300/0/60 | 400/1/60 | 600/2/60 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
