# Lord of Frost — Bloodlines 3.0.9

Estado: **✅ CATALOGADO / COUNTED_SOURCE_PINNED — identidade da Action e contrato auditados**

## Identidade e origem

- **Tipo:** `IAction` registrada pelo Bloodlines no registro de Actions do Vampirism; **não** é uma spell do Iron's/Ars.
- **Registry ID:** `bloodlines:ectotherm_frostlord_action`.
- **Bloodline:** `Ectotherm`.
- **Versão instalada:** `bloodlines-1.21-3.0.9.jar`, com Vampirism `1.10.13`; prova detalhada via source pin `TheDrOfDoctoring/bloodlines@c8fd517d204d09dfcb9a544c17d7df87755eaa5c`.
- **Tratamento semântico:** **COUNTED_SOURCE_PINNED (já contado):** identidade provider-owned no conjunto de 28 Actions normalmente alcançáveis, sob os gates e recursos definidos pelo provider. Este arquivo não adiciona um objeto semântico ao ledger.
- **Execução/settlement:** Vampirism `IActionHandler` e Bloodlines mantêm autoridade de ativação, cooldown, duração, skills, sangue, Souls, Phylactery, efeitos e limpeza; Black Arcana não adiciona custo, cast ou lifecycle duplicado.

## Contrato individual preservado da auditoria do projeto

Defaults:

- cooldown **15 s**;
- duration by rank: **15 / 30 / 60 / 120 s**;
- Lord-of-Frost-duration skill multiplier: **2×**;
- increased attack-damage gate: rank **3** by default;
- attack-damage multipliers by rank config: **1.25 / 1.35 / 1.50 / 1.75**; implementation applies `value - 1` with `ADD_MULTIPLIED_BASE` after the configured rank gate.

If Ice Lord is enabled, activation toggles `icePhasing`; deactivation clears it. Frozen Attack/Slowness Attack crit hooks are evaluated while this action is active.

## Limites e testes

Os números acima são observações/defaults de source-pinned 3.0.9, não valores medidos em `config/` implantado nem resultado de conjuração física. Aplicam-se os gates reais de Bloodline, skill tree, rank, estado e recursos. Verificar no modpack cliente/servidor a interoperabilidade com Vampirism 1.10.13 e demais addons antes de integrar ou certificar efetividade.

**Referências canônicas:** [ACTION-CATALOG.md](../ACTION-CATALOG.md) · [MAGIAS.md](../MAGIAS.md) · [TECHNICAL-AUDIT.md](../TECHNICAL-AUDIT.md) · [INTEGRATION-RULES.md](../INTEGRATION-RULES.md). Documento clean-room: transcrição da auditoria factual do próprio repositório, sem código ou assets upstream.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `bloodlines-1.21-3.0.9.jar`, 849399 bytes, SHA-1 `b14ff359c7530c0e40ca289cc023bd1c19a070af`, SHA-256 `bfe0554df759a68d4603e23f05838adf812e8368a2e78d2ffa9b5645a761b1fc`. Comando reproduzível: `javap -classpath '<JAR>' -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.<Classe>` e `...config.CommonConfig`. Para `bloodlines:ectotherm_frostlord_action` (`EctothermFrostLord`, família Ectotherm), o bytecode SHA-exato prova: defaults declarados — `ectothermLordofFrostIncreasedDamageRank` = `3` (chave de config `ectothermLordofFrostIncreasedDamageRank`); `ectothermLordOfFrostDamageMultiplier` = lista por rank (`defineList`, chave `ectothermLordOfFrostDamageMultiplier`); `ectothermIceLordCooldown` = `15` (chave de config `ectothermIceLordCooldown`); `ectothermLordOfFrostDuration` = lista por rank (`defineList`, chave `ectothermFrostDuration`); `ectothermLordOfFrostMultiplier` = `2.0d` (chave de config `ectothermLordOfFrostMultiplier`); gates/efeitos observados — sem marcador de gate/efeito adicional detectado nesta classe. São **defaults declarados** em `CommonConfig`; o valor efetivo depende de `config/` implantado, rank e skill tree, e o débito/cooldown/duração finais pertencem ao `IActionHandler` do Vampirism — não ao Black Arcana. [Dossiê SHA-exato compartilhado](../EXACT-3.0.9-BYTECODE-ACTION-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
