# Commence Fire

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:commence_fire` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell`) |
| Interfaces | N/A — usa `PendingSummonCastData`; `CommenceFireRifleEntity` e `SummonedFirearmTools` pertencem à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=100`, `manaCostPerLevel=30`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.commencefire.CommenceFire` |
| Auxiliares da mesma raiz | `CommenceFireRifleEntity`, `EntityRegistry.COMMENCE_FIRE_RIFLE`, `DamageTypes.COMMENCE_FIRE`, `MagiAgentSuitEffects`, `SummonedFirearmTools` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("commence_fire", CommenceFire::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `12.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=30`, `baseManaCost=100`, `manaCostPerLevel=30`, `castTime=30` |
| Dano | `3.5 * power/100 * DamageMultiplierServerConfig.damageMultiplier(COMMENCE_FIRE)` |
| Recast | `getActivateCount()=6`; `getDurationTick()=200`; recast com botas usa `MagiAgentSuitEffects.applyBootsRecastCastTime(..., 10, 1, entity)` |
| Mira | `SummonedFirearmTools.resolveAssistedAim(caster, 64, isValidCombatTarget)` |
| Headshot | multiplicador percentual declarado `200` |
| Recoil | `onPreRecastWithWeapon` bloqueia recast se `weapon.duringRecoil()`; `onRecastFinishedWithWeapon` retorna `RELEASE_WEAPON` |
| HUD | `onServerCastTick` atualiza reticle com `castDuration` e hit position; `onServerCastComplete` limpa o reticle |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `commence_fire` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. O primeiro cast cria `CommenceFireRifleEntity` com dano e headshot já calculados.
2. `onCastWithWeapon` reaplica dano/headshot, resolve a mira assistida e chama `damageTarget` apenas se houver entidade válida.
3. `weapon.fire(...)` registra o tipo lógico do impacto (`MISS`/`BLOCK`/`ENTITY`) para a apresentação da arma.
4. Recasts são permitidos somente fora de recoil; em recoil o servidor envia mensagem de erro e não recasta.
5. A conclusão dos recasts libera a arma (`RELEASE_WEAPON`); os `6` disparos são efeitos-filho do mesmo intent de cast.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade válida na mira assistida de `64` blocos |
| Filtro | `CombatTools.isValidCombatTarget(e, caster)` passado a `resolveAssistedAim` |
| Área | sem AOE; tiro pontual, com headshot `200` |
| Dano / tipo de dano | `3.5*power/100*COMMENCE_FIRE`; `DamageTypes.COMMENCE_FIRE` |
| Tempo | `6` recasts; `200` ticks declarados; `30` ticks de cast time no construtor |
| Persistência | arma invocada em memória, liberada ao fim do ciclo de recast |

## 5. Resultado

- Ocupa o nicho de rifle invocável com ciclo limitado de recasts e dano de cabeça amplificado.
- Cada tiro é efeito-filho do mesmo cast; não debita mana nem cooldown adicionais.
- Sem projétil physical independente, cura ou área (`N/A` com justificativa: arma resolvida por raycast assistido).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 30*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `3.5*power/100*COMMENCE_FIRE`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Headshot | multiplicador percentual `200` declarado; aplicação real **NÃO VERIFICADA** |
| Recasts / duração | `6` ativações; `200` ticks no `getDurationTick()` |
| Mana | `100 + 30*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks; recast com botas reduz conforme `applyBootsRecastCastTime(...,10,1,...)` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast LONG cria rifle → mira assistida 64 blocos → dano 3.5*power/100*COMMENCE_FIRE com headshot 200 → recast bloqueado em recoil → 6 ativações → RELEASE_WEAPON`.

## 9. Concepção de nova magia

Assinatura ocupada: rifle com ciclo de seis recasts, headshot amplificado e gate de recoil. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/12.0`, `LIGHTNING_RESOURCE`, `LONG`, `100/30/100/30/30`, dano `3.5*power/100*COMMENCE_FIRE`, `6` recasts, `200` ticks, alcance `64`, headshot `200`, gate de recoil e `applyBootsRecastCastTime(...,10,1,...)` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: rifle com ciclo de seis recasts, headshot amplificado e gate de recoil. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
