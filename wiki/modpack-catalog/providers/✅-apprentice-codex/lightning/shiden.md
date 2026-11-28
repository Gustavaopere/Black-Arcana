# Shiden

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:shiden` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell`) |
| Interfaces | N/A — usa `PendingSummonCastData`; `ShidenKatanaEntity` pertence à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `10.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=50`, `manaCostPerLevel=15`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.shiden.Shiden` |
| Auxiliares da mesma raiz | `ShidenKatanaEntity`, `EntityRegistry.SHIDEN_KATANA`, `DamageTypes.SHIDEN` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("shiden", Shiden::new)` |
| Config | `RARE`, nível 5, cooldown `10.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=1600`, `spellPowerPerLevel=400`, `baseManaCost=50`, `manaCostPerLevel=15`, `castTime=30` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(SHIDEN)` |
| Penetração | `clamp(20 + level*5, 10, 90) / 100` aplicado ao dano bloqueado pela katana |
| Alcance informativo | `getRange()` retorna `ShidenKatanaEntity.getAttackDepth()`, que retorna `5.0` |
| Animação | `setStandby(scale)` usa `1.5 * max(1, scale)`; `scale = max(1, castTime/max(1, castDuration))` |
| Conclusão | sucesso chama `weapon.slash(level)` e retorna `KEEP_WEAPON`; cancelamento retorna `RELEASE_WEAPON` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `shiden` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCastNoWeapon` cria a katana com dano e multiplicador de penetração calculados no cast.
2. `onInitialCastWithWeapon` reaplica dano e penetração quando a arma já existe.
3. `onCastTickWithWeapon` ajusta a animação de standby pela razão entre `castTime` e a duração real de cast.
4. `onCastCompleteWithWeapon` executa `slash(level)` e mantém a arma quando não cancelado.
5. `ATTACK_DEPTH=4.5` declarado na entidade não teve consumo demonstrado no recorte; o alcance informativo da raiz é `getAttackDepth()=5.0`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades atingidas pelo corte da katana |
| Filtro | resolvido em `ShidenKatanaEntity`; a raiz não declara filtro próprio |
| Área | corte orientado; `getRange()` informativo `5.0`, sem AOE permanente |
| Dano / tipo de dano | `power/100 * SHIDEN`; dano reduzido por bloco conforme `clamp(20+level*5,10,90)%`; `DamageTypes.SHIDEN` |
| Tempo | `castTime=30`; animação de standby escalada |
| Persistência | arma mantida após corte bem-sucedido (`KEEP_WEAPON`) |

## 5. Resultado

- Ocupa o nicho de katana carregada com corte final e penetração parcial de bloqueio.
- O corte é efeito-filho do mesmo cast; sem custo adicional demonstrado na raiz.
- Sem projétil, cura ou área persistente (`N/A` com justificativa: fluxo de arma corpo a corpo).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `1600 + 400*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * SHIDEN`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Penetração | `clamp(20+level*5,10,90)%` do dano quando bloqueado |
| Alcance / geometria | `getAttackDepth()=5.0` consumido por `getRange()`; `ATTACK_DEPTH=4.5` sem consumo confirmado |
| Mana | `50 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `10.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks em `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast LONG cria katana → dano power/100*SHIDEN e penetração clamp(20+5n,10,90)% → animação escalada → slash(level) → KEEP_WEAPON`.

## 9. Concepção de nova magia

Assinatura ocupada: katana de corte com penetração de bloqueio dependente de nível. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/5/10.0`, `LIGHTNING_RESOURCE`, `LONG`, `1600/400/50/15/30`, dano `power/100*SHIDEN`, penetração `clamp(20+level*5,10,90)/100`, `getRange()=getAttackDepth()=5.0`, escala `1.5*max(1,scale)`, `slash(level)` e `KEEP_WEAPON` confirmados no artefato 1.0.1.1. `ATTACK_DEPTH=4.5` permanece como constante sem consumo demonstrado.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: katana de corte com penetração de bloqueio dependente de nível. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
