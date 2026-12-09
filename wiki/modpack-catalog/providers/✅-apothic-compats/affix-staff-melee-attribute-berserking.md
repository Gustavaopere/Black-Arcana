# Affix Staff Melee Attribute Berserking

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Registry apotheosis:affix. Ancient Reforging ausente na modlist pinada. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/attribute/berserking`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/berserking.json), blob `566bcc4d0ece079e4a7dfbb853f8b3140a1ff728`; codec `apotheosis:attribute`; atributo `apothic_attributes:overheal`; operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:staff/melee/attribute/vampiric"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.1–0.2 (passo 0.01) |
| apotheosis:uncommon | 0.1–0.2 (passo 0.01) |
| apotheosis:rare | 0.15–0.25 (passo 0.01) |
| apotheosis:epic | 0.15–0.3 (passo 0.01) |
| apotheosis:mythic | 0.2–0.45 (passo 0.01) |

## `apothic_compats:staff/melee/attribute/ancient/berserking`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/ancient/berserking.json), blob `cc2cf21bff0a98044c5182fd2992c492a780b3c7`; codec `apotheosis:attribute`; atributo `apothic_attributes:overheal`; operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:staff/melee/attribute/vampiric"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.4–0.9 (passo 0.01) |

## Execução, targeting, parâmetros e limites

Categoria staff: AbstractStaffItem, MAINHAND, prioridade1000, gate malum; caminho melee/ranged não cria categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria e raridade (NONE excluído); addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), magnitude StepFunction e operação. Atributo no portador, não um ataque. OVERHEAL base0 [0,10], Post direto físico, q=min(newDamage,PRE_DAMAGE_HEALTH), O efetivo, absorção B' = min(.5maxHP,B+qO) quando O>0 e B<.5maxHP; gate directEntity LivingEntity, não assumir bolt. Ver [Scythe Berserking](affix-scythe-attribute-berserking.md). ADD_VALUE soma, ADD_MULTIPLIED_BASE opera sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total, clamp do host.

StepFunction Placebo9.9.2 (fonte pinada e fórmula em [evidência](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md)): N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, normal L em [0,1), persistido até2. Pesos relativos, não chance absoluta.

Confirmação bolt: AbstractBoltProjectileEntity extends ThrowableItemProjectile, onHitEntity source malum:voodoo direct=this, causing=owner; não passa gate direto LivingEntity de AA Overheal. Dossiê nativo AA2.10.1 e fórmula em [Scythe Berserking](affix-scythe-attribute-berserking.md). Melee elegível se fonte direta física; não assumir resultado líquido de absorção.

## Custos, persistência, interoperabilidade e validação

Sem cast, mana, charges ou cooldown próprios do affix (exceto parâmetro explícito se aplicável); staff mantém carga, desgaste e custo nativo de disparo. AFFIXES/RARITY/L da stack; atribuição pelo host; não duplicar proc, loot, dano, estado ou charge. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) delimita produtores; gates e chamadas de impacto relevantes delimitados no complemento causal. Source/JSON pinados, SHA-1 release, sem SHA-256, paridade binária ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
