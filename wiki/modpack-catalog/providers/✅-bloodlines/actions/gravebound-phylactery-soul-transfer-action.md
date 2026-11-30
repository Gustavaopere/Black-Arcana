# Phylactery Soul Transfer — Bloodlines 3.0.9

Estado: **✅ CATALOGADO / COUNTED_SOURCE_PINNED — identidade da Action e contrato auditados**

## Identidade e origem

- **Tipo:** `IAction` registrada pelo Bloodlines no registro de Actions do Vampirism; **não** é uma spell do Iron's/Ars.
- **Registry ID:** `bloodlines:gravebound_phylactery_soul_transfer_action`.
- **Bloodline:** `Gravebound`.
- **Versão instalada:** `bloodlines-1.21-3.0.9.jar`, com Vampirism `1.10.13`; prova detalhada via source pin `TheDrOfDoctoring/bloodlines@c8fd517d204d09dfcb9a544c17d7df87755eaa5c`.
- **Tratamento semântico:** **COUNTED_SOURCE_PINNED (já contado):** identidade provider-owned no conjunto de 28 Actions normalmente alcançáveis, sob os gates e recursos definidos pelo provider. Este arquivo não adiciona um objeto semântico ao ledger.
- **Execução/settlement:** Vampirism `IActionHandler` e Bloodlines mantêm autoridade de ativação, cooldown, duração, skills, sangue, Souls, Phylactery, efeitos e limpeza; Black Arcana não adiciona custo, cast ou lifecycle duplicado.

## Contrato individual preservado da auditoria do projeto

Default cooldown **30 s**. Transfer quantum is hardcoded **5 Souls**.

The action:

1. requires a bound/resolvable Phylactery;
2. removes up to 5 Souls from Phylactery storage;
3. adds as many as fit into the player's current Soul cap;
4. returns unused transfer capacity to the Phylactery;
5. updates cache and syncs state.

This is a transfer, not Soul creation.

## Limites e testes

Os números acima são observações/defaults de source-pinned 3.0.9, não valores medidos em `config/` implantado nem resultado de conjuração física. Aplicam-se os gates reais de Bloodline, skill tree, rank, estado e recursos. Verificar no modpack cliente/servidor a interoperabilidade com Vampirism 1.10.13 e demais addons antes de integrar ou certificar efetividade.

**Referências canônicas:** [ACTION-CATALOG.md](../ACTION-CATALOG.md) · [MAGIAS.md](../MAGIAS.md) · [TECHNICAL-AUDIT.md](../TECHNICAL-AUDIT.md) · [INTEGRATION-RULES.md](../INTEGRATION-RULES.md). Documento clean-room: transcrição da auditoria factual do próprio repositório, sem código ou assets upstream.

## Auditoria bytecode SHA-exata (30/11/2026)

Artefato `bloodlines-1.21-3.0.9.jar`, 849399 bytes, SHA-1 `b14ff359c7530c0e40ca289cc023bd1c19a070af`, SHA-256 `bfe0554df759a68d4603e23f05838adf812e8368a2e78d2ffa9b5645a761b1fc`. Comando reproduzível: `javap -classpath '<JAR>' -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.hunter.gravebound.GraveboundSoulTransferPhylacteryAction` e `...config.HunterBloodlinesConfig` / `...config.CommonConfig`. Para `bloodlines:gravebound_phylactery_soul_transfer_action` (`GraveboundSoulTransferPhylacteryAction`, família Gravebound), o bytecode SHA-exato prova: defaults declarados — `phylacterySoulTransferActionCooldown` = `30` (`defineInRange`, chave `phylacterySoulTransferActionCooldown`); marcadores de gate/efeito — sem marcador adicional de gate/efeito detectado nesta classe. São **defaults declarados**, não valores de `config/` implantado, débito realizado ou resultado de servidor; o `IActionHandler` do Vampirism e o estado Gravebound mantêm autoridade de custo, duração e limpeza. [Dossiê SHA-exato compartilhado](../EXACT-3.0.9-GRAVEBOUND-ACTIONS-BYTECODE-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
