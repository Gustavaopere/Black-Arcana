# Alshanex 5.1 — parâmetros dos consumíveis de progressão

Evidência SHA-exata: [run 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648), success no HEAD `e3d9dddf35b9edcf5866bc8d9902d259c4a93eaf`. Sonda existente `docs/qa/alshanex_51_switcheroo.py` com os três publishers pinados; reproduzir usando os argumentos `--alshanex`, `--irons`, `--familiarslib` e `--verify` conforme [selo do altar](EXACT-5.1-RITUAL-ALTAR.json). Não executa Minecraft nem demonstra igualdade binária com a instalação. Authority do consumo: FamiliarsLib 2.1.

## Enum e limites

`net/alshanex/familiarslib/util/consumables/FamiliarConsumableSystem$ConsumableType`, class SHA-256 `3bafc2b6f611c26edd99a86de5e9f81ad66b9697d7a9db59b2ecf2455b8a8865`; `<clinit>()V` code SHA-256 `89569fd57e56c0a284a57f90211e9e59b9e9ba33abbc1435fc474be9323c618e`.

| Tipo | ID | bônus por tier | limite por tier | offsets de inicialização |
|---|---:|---|---|---|
| ARMOR | 0 | 2, 3, 4 | 10, 16, 20 | 4–46 |
| HEALTH | 1 | 10, 25, 50 | 50, 100, 150 | 53–99 |
| SPELL_POWER | 2 | 3, 5, 15 | 15, 30, 45 | 106–149 |
| SPELL_RESIST | 3 | 3, 5, 15 | 15, 30, 45 | 156–199 |
| ENRAGED | 5 | 1 | 10 | 206–230 |
| BLOCKING | 6 | 1 | 1 | 237–261 |

O ID serializado não é o ordinal nos últimos dois tipos. `getTierBonus(I)I` (code `48ab6286d1f3f42691be4f846c397811536dc37d5d0e93ba5fe1f7272369245a`) e `getTierLimit(I)I` (code `b2aeec87c287697c5f1be82b68c654550dd62a5c6b87b9a2f5976d2ced0f4529`) indexam arrays em tier−1. `FamiliarConsumableComponent.getBonus()I` / `getLimit()I` delegam diretamente ao enum (ambos @8; code SHA-256 `bc7a2bea7c3c631aee6c7c34259b98b16a7176064ae11e6f13577049a774e6a0` / `bf0d0c7b55848cc27a48bcba8a4f5b6c4788b89a4dcd15a910a5e593c20ca5ec`).

## Aplicação e autoridade

`FamiliarConsumableIntegration.handleConsumableInteraction(AbstractSpellCastingPet,Player,ItemStack):InteractionResult` code `faa494619e3c1fdf179430b183fc3dcef1b1f9043bbc020cfc2298e98e597e01`: sem componente retorna PASS (@1–9); cliente retorna CONSUME (@20→365), sem aplicar. Servidor lê C e limite do próprio item; C≥limite retorna FAIL (@41–109); tier acima de getMaxUsableTier retorna FAIL (@119–194). O helper `getMaxUsableTier(ConsumableData,ConsumableType):int` code `3748d089a73d8f66811eeb388cb545a9e4ef848fd9c92f160ff5dcac8998b5a7` percorre tiers de máximo até 1, retornando o primeiro cujo limite excede C (@7–30), ou 0; isso não prova exigência de usar tiers inferiores primeiro. No ramo aceito, C'=min(C+bônus,limite) (@222–247); `ConsumableData.setValue` limita 0..255 antes de guardar em campo byte (code `bb291a74d1dcc81ca25b57bcf60b34f095ece7958e7301fbeb2a4af2ab2f5735` @0–16). `updateConsumableData` chama saveToEntityNBT (@2; code `a148d682947408ada6f5af8b16f9d1f4c7655d2dc2449597ef83ff161d541d3c`); reaplica atributos @259; apenas HEALTH solicita setHealth(getMaxHealth()) @269–272; depois shrink(1) @277, efeitos nativos @358 e SUCCESS @361. Não presumir isenção criativa. A entrada via mobInteract e ownership permanece documentada no contrato do altar.

`FamiliarConsumableSystem.applyAttributeModifiers(AbstractSpellCastingPet,ConsumableData):void` code `8ed6958f3ca25e657bf0f206754f467cb94a61ab384c872189464df61752a20d`: remove modificadores anteriores @1; para cada acumulado positivo e atributo existente: ARMOR ADD_VALUE C' (@5–48); MAX_HEALTH ADD_MULTIPLIED_BASE C'/100 (@52–106); SPELL_POWER e SPELL_RESIST de Iron's ADD_MULTIPLIED_BASE C'/100 (@110–228); ENRAGED ATTACK_DAMAGE ADD_VALUE 0,5×C' (@232–289). O ramo BLOCKING não instala modificador nesse método; exige consumidor de bloqueio separado. Não confundir modificador solicitado com dano efetivo, cura física ou cast. Limites por tier não são caps universais sobre atributos da engine.

## Aquisição e limites

Os três Life Fruit têm receitas stock vanilla documentadas nas fichas; o consumo não depende do Shrinkinator. Armor Plate e Magic Resist I mantêm a pendência do consumidor de shrinking como mecanismo separado; não atribuir tempo/custo não provado. O loot table `data/alshanex_familiars/loot_table/entities/additional_power_essence.json` (SHA-256 `7a4542b80664df7a55b8a1fc3d4f2c67c181e5d4fcf09f77505f90853aae5810`) declara Magic Power I, uma rolagem, killed_by_player e chance 0,50 sem Looting; com Looting nível L≥1, 0,55+0,05×(L−1) como parâmetro declarado. O vínculo exato do modificador ao loot table e tipos de alvo ainda precisa confirmação. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.

## Revisão de aquisição stock

Replay 47685863463 fecha IDs dos loot tables Magic Power I e Strange Mushroom, inclusive shearing/bogged. [Vínculos](EXACT-5.1-LOOT-BINDINGS.md). Tempo de shrinking ainda pendente.
