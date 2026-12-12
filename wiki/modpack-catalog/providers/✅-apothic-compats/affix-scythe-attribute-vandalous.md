# Affix Scythe Attribute Vandalous

**Estado:** ✅ contrato técnico estático certificado; NO_MUTATION; hook e QA físico não verificados.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/vandalous

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/vandalous.json), blob `a0e5912f1b8d5a913e301b179d1aee9d6630c867`; codec apotheosis:attribute; atributo `lodestone:magic_damage`, operação `add_multiplied_base`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:uncommon | 0.05–0.25 (passo 0.01) |
| apotheosis:rare | 0.15–0.35 (passo 0.01) |
| apotheosis:epic | 0.18–0.48 (passo 0.01) |
| apotheosis:mythic | 0.25–0.55 (passo 0.01) |

### apothic_compats:scythe/attribute/ancient/vandalous

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/vandalous.json), blob `305231127c2268bbbc78452d270219b2311efbba`; codec apotheosis:attribute; atributo `lodestone:magic_damage`, operação `add_multiplied_base`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 0.5–0.95 (passo 0.01) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não ataque independente. ADD_VALUE soma antes de ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_BASE acrescenta fração do valor após aditivos; ADD_MULTIPLIED_TOTAL multiplica composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

Atributo lodestone:magic_damage, ADD_MULTIPLIED_BASE. [MalumScytheItem e MagicScytheItem](EVIDENCE-MALUM-SCYTHE-1.8.2.md): MagicScytheItem mescla MAGIC_DAMAGE ADD_VALUE MAINHAND; getScytheDamage usa attacker MAGIC_DAMAGE atual salvo boomerang, que usa campo magicDamage. ReboundHandler captura valor no lançamento; AbstractScytheProjectileEntity, sucesso em alvo living e magicDamage>0 e não morto, hurt VOODOO(magicDamage). Não confundir com todo dano mágico. Registro, clamp e rotas delimitados abaixo.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento do consumidor — Lodestone 1.8.2

MAGIC_DAMAGE base 0, [0,2048], syncable; ADD_VALUE soma, ADD_MULTIPLIED_BASE escala base após aditivos, sem criar dano sobre zero isolado. Post originalDamage>0, causing LivingEntity, c:can_trigger_magic_damage, atributo >0 e alvo vivo solicita minecraft:magic(M), com M×getAttackStrengthScale(0) para Player salvo tag de exceção; zera invulnerableTime, não confere retorno hurt. Pre mágico pode aplicar resistência/proficiência; não duplicar solicitação nativa. Scythe MAINHAND: Rebound captura M lançamento e solicita voodoo após hit elegível; Ascension lê M e aplica multiplicadores nativos. Ambos podem integrar trigger Post stock; não presumir soma garantida nem substituir snapshot por atributo atual. Custos/CD nativos na evidência.

[Evidência de registro, fórmulas, tags, eventos, blobs e limites](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). Condicionado à classificação/slot e dependências; sem paridade JAR, launch, config efetiva, hook mutador ou QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
