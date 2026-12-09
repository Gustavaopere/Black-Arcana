# Affix Scythe Attribute Giant Slaying

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/giant_slaying

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/giant_slaying.json), blob `1df2c46a74ccfb4394f57fc71e0e19af0b7fe54f`; codec apotheosis:attribute; atributo `apothic_attributes:current_hp_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"pinnacle":{"quality":2.5,"weight":15}}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:epic | 0.1–0.2 (passo 0.01) |
| apotheosis:mythic | 0.1–0.25 (passo 0.01) |

### apothic_compats:scythe/attribute/ancient/giant_slaying

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/giant_slaying.json), blob `9e8ef4f33bdb14017e01c2de9cdaf1b95803a124`; codec apotheosis:attribute; atributo `apothic_attributes:current_hp_damage`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"pinnacle":{"quality":5,"weight":20}}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 0.3–0.7 (passo 0.01) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não um ataque independente. ADD_VALUE soma à base antes da fase ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_TOTAL multiplica valor composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

CURRENT_HP_DAMAGE base0 [0,1]; [§ Dano auxiliar](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#dano-auxiliar), LivingIncomingDamageEvent LOWEST servidor, direto físico, alvo vivo, !noRecurse. q=vida atual alvo×atributo (não maxHP); gate q>.001 e força h>=.55, D=q×h, se marker sweep nativo D=min(D,1+ratio×D). Tipo physical current_hp_damage, cannot_critically_strike, não bypass armor; ordem currentHP,fire,cold, trackers por tipo, se mata cancela evento original. Não garantir marker para sweep Malum; Rebound não passa directEntity.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
