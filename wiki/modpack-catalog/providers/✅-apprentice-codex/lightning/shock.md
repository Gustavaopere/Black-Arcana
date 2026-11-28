# Shock

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:shock` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; `TargetingResult` e `ShockBoltEntity` pertencem à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `COMMON` |
| Níveis declarados | 1–10 (`setMaxLevel(10)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `1.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=15`, `manaCostPerLevel=2`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.shock.Shock` |
| Auxiliares da mesma raiz | `ShockBoltEntity`, `EntityRegistry.SHOCK_BOLT`, `DamageTypes.SHOCK`, `KnockbackTypes.DEFAULT` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("shock", Shock::new)` |
| Config | `COMMON`, nível 10, cooldown `1.0`, `LIGHTNING_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | <init>: `baseSpellPower=500`, `spellPowerPerLevel=50`, `baseManaCost=15`, `manaCostPerLevel=2`, `castTime=0` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(SHOCK)` |
| Targeting | `raycastFromEyeWithAimAssist` alcance `24`, largura `1.0` e depois `4.0`; `resolutePartEntity` no acerto |
| Tiro vazio | segmento de olho com `ClipContext.Block.COLLIDER`/`Fluid.NONE` até `16` blocos |
| Relâmpago visual | início `eye(1.0)+(0,-0.22,0)+look*0.55`; `setup(end, 5+nextInt(4), nextInt(), !emptyShot)` |
| Knockback | `CombatTools.applySpellDamage(..., DamageTypes.SHOCK, KnockbackTypes.DEFAULT)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `shock` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` executa somente no servidor: resolve o alvo, aplica dano se houver entidade e sempre cria o bolt visual.
2. `resolveCastTarget` tenta primeiro raycast estreito (`1.0`) e, na ausência de entidade, raycast largo (`4.0`); se ambos falham, cria `TargetingResult(null, posicao, emptyShot=true)`.
3. `resolveEmptyShotPosition` usa clip de bloco com `COLLIDER`/`NONE` até `16` blocos; sem bloco, usa o fim do segmento.
4. `spawnShockBolt` calcula yaw/pitch para o impacto, gera vida `5–8` ticks e semente aleatória, e marca `hitEntity=!emptyShot`.
5. O dano é provider-owned e usa `DamageTypes.SHOCK`; o bolt é efeito-filho do mesmo cast.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade válida no raycast com aim assist, com resolução de multiparte |
| Filtro | `CombatTools.isValidCombatTarget(target, caster)` nos dois raios |
| Área | raycast estreito `1.0`, depois largo `4.0`; alcance `24` |
| Dano / tipo de dano | `power/100 * SHOCK`; `DamageTypes.SHOCK`; `KnockbackTypes.DEFAULT` |
| Tempo | `castTime=0`, cooldown `1.0` s; bolt vive `5–8` ticks |
| Persistência | bolt em memória; tiro vazio não aplica dano |


## 5. Resultado

- Ocupa o nicho de choque instantâneo com dois raios de assistência e fallback visual.
- O bolt de tiro vazio é apresentação, não uma segunda magia nem fonte de dano.
- Sem invocação persistente, cura ou AOE (`N/A` com justificativa: acerto pontual com raycast).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `500 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * SHOCK`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Targeting / tiro vazio | alcance `24`; larguras `1.0` e `4.0`; segmento vazio `16` |
| Bolt | vida `5+nextInt(4)` ticks; `hitEntity=!emptyShot` |
| Mana | `15 + 2*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `1.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`onCast servidor → raycast 1.0 → fallback 4.0 → fallback vazio 16 → dano power/100*SHOCK com knockback DEFAULT → bolt 5–8 ticks (visual)`.

## 9. Concepção de nova magia

Assinatura ocupada: choque pontual com dupla assistência e bolt de fallback. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `COMMON/10/1.0`, `LIGHTNING_RESOURCE`, `INSTANT`, `500/50/15/2/0`, dano `power/100*SHOCK`, alcance `24`, raios `1.0`/`4.0`, tiro vazio `16`, bolt `5+nextInt(4)`, origem `eye-0.22+look*0.55` e `KnockbackTypes.DEFAULT` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: choque pontual com dupla assistência e bolt de fallback. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
