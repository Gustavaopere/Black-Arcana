# Affix Scythe Executing

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/executing

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/executing.json), blob `067dba48adeb618d2e8937194146a69c39c886f5`; codec apotheosis:executing.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Limiar HP/maxHP |
|---|---:|
| apotheosis:epic | 0.1–0.2 (passo 0.01) |
| apotheosis:mythic | 0.15–0.25 (passo 0.01) |

### apothic_compats:scythe/ancient/executing

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/ancient/executing.json), blob `7f68efba286f34e8c04d03bad04086e2a2772e57`; codec apotheosis:executing.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Limiar HP/maxHP |
|---|---:|
| ancientreforging:ancient | 0.35–0.6 (passo 0.01) |

## Execução, efeito, targeting e parâmetros

Categoria Scythe MalumScytheItem MAINHAND, raridades conforme dados. [Dispatcher nativo](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): EnchantmentHelperMixin TAIL doPostAttackEffectsWithItemSource, source.getEntity LivingEntity, todos slots user, gems antes de affixes, i-frame temporário no dispatch.  [ExecutingAffix 8.8.0](../✅-apotheosis/affixes/melee/executing.md): doPostAttack, servidor, força local>=.98, alvo LivingEntity não deadOrDying, HP/maxHP estritamente menor que StepFunction, sem RNG. Fonte apotheosis:execute com user; exhaustion100 scaling never. callCheckTotemDeathProtection(src) true evita ramo de morte; false: som de morte, setLastHurtByMob, setLastHurtByPlayer se Player, CombatTracker.recordDamage(src,99999), setHealth(0), die(src). 99999 é registro, não hurt nem dano real. Não passa mitigação normal; LivingDeathEvent cancelável, não garantir morte. Sem nova rolagem, mana, cooldown ou AOE própria. Malum rota melee altera source do hurt, mas execução só pelo dispatcher Apotheosis e força local; não presumir que arremesso atualiza strength.

StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta. 

## Custos, estado, interoperabilidade e validação

Não há mana, charges ou cast próprio; custos do ataque/arma nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee/sweep/Rebound, autoria e snapshot. Não replicar rota de morte ou loot; authority do host, sem hook mutador. Dados e condições pinados, SHA-1 release, sem paridade binária, config efetiva ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
