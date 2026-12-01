# Wall Climb — Bloodlines 3.0.9

Estado: **✅ CATALOGADO / COUNTED_SOURCE_PINNED — identidade da Action e contrato auditados**

## Identidade e origem

- **Tipo:** `IAction` registrada pelo Bloodlines no registro de Actions do Vampirism; **não** é uma spell do Iron's/Ars.
- **Registry ID:** `bloodlines:zealot_wall_climb_action`.
- **Bloodline:** `Zealot`.
- **Versão instalada:** `bloodlines-1.21-3.0.9.jar`, com Vampirism `1.10.13`; prova detalhada via source pin `TheDrOfDoctoring/bloodlines@c8fd517d204d09dfcb9a544c17d7df87755eaa5c`.
- **Tratamento semântico:** **COUNTED_SOURCE_PINNED (já contado):** identidade provider-owned no conjunto de 28 Actions normalmente alcançáveis, sob os gates e recursos definidos pelo provider. Este arquivo não adiciona um objeto semântico ao ledger.
- **Execução/settlement:** Vampirism `IActionHandler` e Bloodlines mantêm autoridade de ativação, cooldown, duração, skills, sangue, Souls, Phylactery, efeitos e limpeza; Black Arcana não adiciona custo, cast ou lifecycle duplicado.

## Contrato individual preservado da auditoria do projeto

Defaults:

- cooldown **20 s**;
- duration **15 s**;
- vertical climb speed **0.3**.

While active, the implementation changes Y velocity only on the **client side** when horizontal collision is detected; crouching sets the climb speed to zero and fall distance is cleared. Because movement authority is client-sensitive here, dedicated-server/movement-mod QA is mandatory before Black Arcana depends on the result.

## Limites e testes

Os números acima são observações/defaults de source-pinned 3.0.9, não valores medidos em `config/` implantado nem resultado de conjuração física. Aplicam-se os gates reais de Bloodline, skill tree, rank, estado e recursos. Verificar no modpack cliente/servidor a interoperabilidade com Vampirism 1.10.13 e demais addons antes de integrar ou certificar efetividade.

**Referências canônicas:** [ACTION-CATALOG.md](../ACTION-CATALOG.md) · [MAGIAS.md](../MAGIAS.md) · [TECHNICAL-AUDIT.md](../TECHNICAL-AUDIT.md) · [INTEGRATION-RULES.md](../INTEGRATION-RULES.md). Documento clean-room: transcrição da auditoria factual do próprio repositório, sem código ou assets upstream.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `bloodlines-1.21-3.0.9.jar`, 849399 bytes, SHA-1 `b14ff359c7530c0e40ca289cc023bd1c19a070af`, SHA-256 `bfe0554df759a68d4603e23f05838adf812e8368a2e78d2ffa9b5645a761b1fc`. Comando reproduzível: `javap -classpath '<JAR>' -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.<Classe>` e `...config.CommonConfig`. Para `bloodlines:zealot_wall_climb_action` (`ZealotWallClimbAction`, família Zealot), o bytecode SHA-exato prova: defaults declarados — `zealotWallClimbCooldown` = `20` (chave de config `zealotWallClimbCooldown`); `zealotWallClimbDuration` = `15` (chave de config `zealotWallClimbDuration`); `zealotWallClimbSpeed` = `0.3d` (chave de config `zealotWallClimbSpeed`); gates/efeitos observados — setDeltaMovement (escrita de velocidade do jogador). São **defaults declarados** em `CommonConfig`; o valor efetivo depende de `config/` implantado, rank e skill tree, e o débito/cooldown/duração finais pertencem ao `IActionHandler` do Vampirism — não ao Black Arcana. [Dossiê SHA-exato compartilhado](../EXACT-3.0.9-BYTECODE-ACTION-CONTRACTS.md). Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado.
