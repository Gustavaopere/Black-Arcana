# Affix Scythe Attribute Violent

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/violent

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/violent.json), blob `93baf9cc653bfdf0327e14d254d49903f9de5d91`; codec apotheosis:attribute; atributo `minecraft:generic.attack_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:common | 2–3 (passo 0.25) |
| apotheosis:uncommon | 2–3 (passo 0.25) |
| apotheosis:rare | 3–5 (passo 0.25) |
| apotheosis:epic | 4–6 (passo 0.25) |
| apotheosis:mythic | 5–8 (passo 0.25) |

### apothic_compats:scythe/attribute/ancient/violent

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/violent.json), blob `eeefe1d187688601ebdb25d287a9802f570d269c`; codec apotheosis:attribute; atributo `minecraft:generic.attack_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 10–16 (passo 0.25) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não ataque independente. ADD_VALUE soma antes de ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_BASE acrescenta fração do valor após aditivos; ADD_MULTIPLIED_TOTAL multiplica composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

ATTACK_DAMAGE base registro2/jogador1 [0,2048], ADD_VALUE soma antes de multiplicadores base/total e clamp; [§ Dano base](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#dano-base-e-cadência): Player.attack lê atributo, exceto riptide; carga h=clamp((ticker+.5)/(20/S),0,1), base ×(.2+.8h²), bônus encantamento ×h, crítico/hurt e mitigação. Malum muda source no hurt; sweep usa dano Pre como base; Rebound snapshot de baseDamage no lançamento, não novo valor a cada hit. Não presume aumento de magia/VOODOO ou dano final fixo.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
