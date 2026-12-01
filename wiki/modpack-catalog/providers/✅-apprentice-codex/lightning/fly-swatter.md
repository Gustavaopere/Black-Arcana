# Fly Swatter

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:fly_swatter` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell`) |
| Interfaces | N/A — usa `PendingSummonCastData`; `PendingLock`/`LockOnRayCastData`, launcher e projétil pertencem à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=70`, `manaCostPerLevel=20`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.flyswatter.FlySwatter` |
| Auxiliares da mesma raiz | `FlySwatterLauncherEntity`, `FlySwatterProjectileEntity`, `FlySwatterTrajectory`, `EntityRegistry.FLY_SWATTER_LAUNCHER`, `SyncTargetingDataPacket`, `DamageTypes.FLY_SWATTER` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("fly_swatter", FlySwatter::new)` |
| Config | `EPIC`, nível 3, cooldown `12.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=70`, `manaCostPerLevel=20`, `castTime=30` |
| Dano | `3.0 * power/100 * DamageMultiplierServerConfig.damageMultiplier(FLY_SWATTER)` |
| Trava | `getActivateCount()=clamp(level+3,1,8)`; `getDurationTick()=120`; `findLookCombatTarget(caster,128.0,1.0)` |
| Lançador | `setRadius(3.0)`, `setDamage(...)`, `addLockOnTarget(target)` |
| Sincronização | `SyncTargetingDataPacket` enviado ao jogador no pre-cast quando `pending.target.resolve(server)` é `LivingEntity` |
| Recast | botas usam `applyBootsRecastCastTime(this,10,5,caster)`; timeout/`USED_ALL_RECASTS` chama `startFiring` e retorna `RELEASE_WEAPON`; demais resultados retornam `DISCARD_WEAPON` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `fly_swatter` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onPreRecastWithWeapon` exige um alvo válido em `128` blocos e grava `LockOnRayCastData` no `PendingLock`; sem alvo, envia erro e retorna `false`.
2. `onServerPreCast` resolve o alvo no servidor e envia `SyncTargetingDataPacket` ao jogador.
3. `onCastNoWeapon` cria o lançador com raio `3.0` e dano calculado; `onCastWithWeapon` reaplica dano e adiciona o alvo travado.
4. `isSummonWeaponValid` exige que a arma não tenha sido liberada; `onPreRecastNoWeapon` retorna `false`.
5. Ao timeout ou esgotamento dos recasts, o lançador inicia o disparo e a arma é liberada; outros desfechos descartam a arma sem disparar.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | `LivingEntity` resolvida pela trava de olho até `128` blocos |
| Filtro | `CombatTools.findLookCombatTarget(caster,128.0,1.0)`; alvo nulo rejeita o recast |
| Área | raio `3.0` no lançador; trajetória guiada pela entidade |
| Dano / tipo de dano | `3.0*power/100*FLY_SWATTER`; `DamageTypes.FLY_SWATTER` |
| Tempo | `1–8` ativações, `120` ticks declarados, `castTime=30` |
| Persistência | alvo travado em `PendingLock` durante o cast; sincronização por pacote dedicado |

## 5. Resultado

- Ocupa o nicho de lançador com trava de alvo e sequência limitada de mísseis guiados.
- Cada disparo é efeito-filho do mesmo cast; sem custo por recast demonstrado na raiz.
- Sem cura ou área permanente (`N/A` com justificativa: fluxo de trava + projétil).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `3.0*power/100*FLY_SWATTER`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Trava | `clamp(level+3,1,8)` ativações; `120` ticks; alcance de trava `128` |
| Área | raio `3.0` no lançador |
| Mana | `70 + 20*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks; recast com botas usa `applyBootsRecastCastTime(...,10,5,...)` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-recast trava alvo em 128 blocos → SyncTargetingDataPacket → cria lançador raio 3 → até 8 ativações → timeout/USED_ALL_RECASTS inicia disparo e libera; demais ramos descartam`.

## 9. Concepção de nova magia

Assinatura ocupada: lançador com trava explícita, sequência limitada e sincronização dedicada. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/3/12.0`, `LIGHTNING_RESOURCE`, `LONG`, `100/50/70/20/30`, dano `3.0*power/100*FLY_SWATTER`, `clamp(level+3,1,8)`, `120` ticks, trava `128/1.0`, raio `3.0`, `SyncTargetingDataPacket` e os quatro desfechos de recast confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: lançador com trava explícita, sequência limitada e sincronização dedicada. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
