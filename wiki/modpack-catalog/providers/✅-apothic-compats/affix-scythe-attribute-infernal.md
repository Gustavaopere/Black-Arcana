# Affix Scythe Attribute Infernal

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/infernal

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/infernal.json), blob `20c8b5472d81684932a6d0051bd8bde9f7d1001c`; codec apotheosis:attribute; atributo `apothic_attributes:fire_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:scythe/attribute/glacial"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:uncommon | 2–4 (passo 0.25) |
| apotheosis:rare | 2–5 (passo 0.25) |
| apotheosis:epic | 4–6 (passo 0.25) |
| apotheosis:mythic | 4–10 (passo 0.25) |

### apothic_compats:scythe/attribute/ancient/infernal

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/infernal.json), blob `6c1d49d4cb8ee89ec5f909061b508d370065f4b9`; codec apotheosis:attribute; atributo `apothic_attributes:fire_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:scythe/attribute/glacial"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 8–20 (passo 0.25) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não ataque independente. ADD_VALUE soma antes da fase ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_TOTAL multiplica valor composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

FIRE_DAMAGE base0 [0,1000]. [§ Dano auxiliar](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#dano-auxiliar): servidor, directEntity LivingEntity e físico sem exclusão, alvo vivo, !noRecurse, q=atributo efetivo; gate q>.001 e h>=.55, D=q×h, marker sweep nativo se existente D=min(D,1+ratio×D). Tipo fire_damage magic/bypasses_armor, não is_fire stock; após hurt=true applyPostFireDamage soma int(10D) a remainingFireTicks. D é pedido, não HP perdido; fogo nativo subsequente, imunidade/ambiente. Rebound não passa gate directEntity. Não confundir com fogo de arma ou duração fixa de dano.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
