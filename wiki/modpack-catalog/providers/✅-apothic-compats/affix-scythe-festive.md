# Affix Scythe Festive

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/festive

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/festive.json), blob `fc6a634064a26da7e0081c79249882654bd0f237`; codec apotheosis:festive.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Chance | Rolls cópias |
|---|---:|---:|
| apotheosis:epic | 0.02–0.05 (passo 0.005) | 20 |
| apotheosis:mythic | 0.03–0.06 (passo 0.005) | 20 |

### apothic_compats:scythe/ancient/festive

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/ancient/festive.json), blob `963c6e1bd6218197cb18b94a7dd73ef703cf584d`; codec apotheosis:festive.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Chance | Rolls cópias |
|---|---:|---:|
| ancientreforging:ancient | 0.05–0.12 (passo 0.005) | 20 |

## Execução, efeito, targeting e parâmetros

Categoria Scythe MalumScytheItem MAINHAND, raridades conforme dados. Consumidor LivingDropsEvent, não cast no hit. [FestiveAffix 8.8.0](../✅-apotheosis/affixes/melee/festive.md): AdventureEvents.drops(LivingDropsEvent) LOW, source.getEntity Player, streamAffixes mainhand atual; rejeita vítima Player, apoth.no_pinata, drops vazios e instância inválida. nextFloat < chance. Snapshot drops elegíveis; rolls cópias por ItemEntity original, total rolls+1 incluindo original; não nova loot roll, não multiplicar drops já duplicados por iteração. Exclui stack marcada ou apotheosis:cannot_be_duplicated (occultism:soul_shattered opcional stock). Reposiciona drops na vítima, velocidade x/z [-.3,.3), y [.3,.6), som/partícula sem dano. deathMark LOW marca equipamento e ItemHandler.ENTITY modifiable de não Player; boolean em memória ItemStackMixin propagado por copy, limpeza LOWEST receiveCanceled, opt-out persistent data. Eventos/other mods podem alterar drops finais. Rebound snapshot damage não assegura mainhand correto na fase drops; fonte exige player e stack atual. Sem mana, cooldown ou dano próprio.

StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta. 

## Custos, estado, interoperabilidade e validação

Não há mana, charges ou cast próprio; custos do ataque/arma nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee/sweep/Rebound, autoria e snapshot. Não replicar rota de morte ou loot; authority do host, sem hook mutador. Dados e condições pinados, SHA-1 release, sem paridade binária, config efetiva ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
