# Affix Staff Executing

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Registry apotheosis:affix. Ancient Reforging ausente na modlist pinada. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/executing`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/executing.json), blob `d32a9b63c10fdc285074c8b865cc070827fe6956`; codec `apotheosis:executing`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Limiar HP/maxHP |
|---|---|
| apotheosis:epic | 0.1–0.2 (passo 0.01) |
| apotheosis:mythic | 0.15–0.25 (passo 0.01) |

## `apothic_compats:staff/ancient/executing`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ancient/executing.json), blob `0690b88608930776ea4f51981960e55a20409253`; codec `apotheosis:executing`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Limiar HP/maxHP |
|---|---|
| ancientreforging:ancient | 0.35–0.6 (passo 0.01) |

## Execução, targeting, parâmetros e limites

Categoria staff: AbstractStaffItem, MAINHAND, prioridade1000, gate malum; caminho melee/ranged não cria categoria distinta. [ExecutingAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/ExecutingAffix.java) blob d09df531201b110ccc575bd6c67faf6c0002a0e9; doPostAttack exige força local>=.98, servidor, alvo LivingEntity não deadOrDying, HP/maxHP estritamente menor que limiar. Cria source apotheosis:execute com user; callCheckTotemDeathProtection true impede morte; caso contrário som, autoria lastHurtByMob/player, registro CombatTracker 99999, setHealth(0), die(src). 99999 não é hurt. Evento de morte pode ser cancelado. Sem RNG/aoe/CD próprio. [Contrato nativo](../✅-apotheosis/affixes/melee/executing.md). Não presumir força local ou dispatch em todo bolt.

StepFunction Placebo9.9.2 (fonte pinada e fórmula em [evidência](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md)): N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, normal L em [0,1), persistido até2. Pesos relativos, não chance absoluta.

Dispatcher [EnchantmentHelperMixin](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md) TAIL doPostAttackEffectsWithItemSource, source.getEntity LivingEntity, todos slots do user, gems antes de affixes, janela i-frame temporária. Bolt VOODOO tem causing owner vivo, direct bolt; fonte não demonstra todo hurt chegando ao dispatcher ou força local >=.98. Scope do contrato: efeitos quando gate nativo é satisfeito; não afirmar proc por disparo.

## Custos, persistência, interoperabilidade e validação

Sem cast, mana, charges ou cooldown próprios do affix (exceto parâmetro explícito se aplicável); staff mantém carga, desgaste e custo nativo de disparo. AFFIXES/RARITY/L da stack; atribuição pelo host; não duplicar proc, loot, dano, estado ou charge. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) delimita produtores; gates e chamadas de impacto relevantes delimitados no complemento causal. Source/JSON pinados, SHA-1 release, sem SHA-256, paridade binária ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
