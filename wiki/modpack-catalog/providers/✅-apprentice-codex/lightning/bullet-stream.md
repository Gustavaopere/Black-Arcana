# Bullet Stream

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:bullet_stream` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell`) |
| Interfaces | N/A — usa `PendingSummonCastData`; `BulletStreamMinigunEntity` pertence à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=3`, `manaCostPerLevel=2`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.bulletstream.BulletStream` |
| Auxiliares da mesma raiz | `BulletStreamMinigunEntity`, `EntityRegistry.BULLET_STREAM_MINIGUN`, `DamageTypes.BULLET_STREAM` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("bullet_stream", BulletStream::new)` |
| Config | `EPIC`, nível 3, cooldown `12.0`, `LIGHTNING_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | <init>: `baseSpellPower=20`, `spellPowerPerLevel=100`, `baseManaCost=3`, `manaCostPerLevel=2`, `castTime=600` |
| Dano | `(0.5 + power/100) * DamageMultiplierServerConfig.damageMultiplier(BULLET_STREAM)` |
| Canhão | `setSpellLevel`, `setDamage`, `setRange(32)`, `setSpinUpDelayTick(40)` |
| Cast time efetivo | `getEffectiveCastTime` retorna o `castTime` bruto, sem redução por recast |
| Conclusão | `CompleteCastTypes.RELEASE_WEAPON` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `bullet_stream` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCastNoWeapon` cria a minigun com nível, dano, alcance `32` e spin-up de `40` ticks.
2. `getEffectiveCastTime` mantém os `600` ticks do construtor apesar de `CastType.CONTINUOUS`.
3. `onCastTickWithWeapon` não modifica a arma; o disparo é gerenciado pela entidade.
4. `onCastCompleteWithWeapon` sempre libera a arma (`RELEASE_WEAPON`), inclusive quando o cast é cancelado.
5. O dano depende do poder no momento do cast; disparos subsequentes são efeitos-filho do mesmo intent.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade válida no caminho de tiro da minigun, até `32` blocos |
| Filtro | resolvido em `BulletStreamMinigunEntity`; a raiz não declara filtro próprio |
| Área | sem AOE; fluxo contínuo de tiros pontuais |
| Dano / tipo de dano | `0.5 + power/100`, multiplicado por `BULLET_STREAM`; `DamageTypes.BULLET_STREAM` |
| Tempo | spin-up `40` ticks; `castTime=600` bruto |
| Persistência | arma em memória, liberada ao fim do cast contínuo |

## 5. Resultado

- Ocupa o nicho de metralhadora canalizada com spin-up e duração longa.
- Cada tiro é efeito-filho do mesmo cast; sem mana por tiro demonstrada na raiz.
- Sem projétil independente, cura ou área (`N/A` com justificativa: fluxo de arma invocada).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `20 + 100*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano por tiro | `0.5 + power/100`, multiplicado por `BULLET_STREAM`; instalado **NÃO VERIFICADO** |
| Alcance / spin-up | `32` blocos; `40` ticks |
| Mana | `3 + 2*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `600` ticks brutos em `CastType.CONTINUOUS` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast CONTINUOUS cria minigun (alcance 32, spin-up 40) → dispara fluxo com dano 0.5+power/100 → conclusão sempre RELEASE_WEAPON`.

## 9. Concepção de nova magia

Assinatura ocupada: canalização longa de metralhadora com spin-up e dano aditivo fixo. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/3/12.0`, `LIGHTNING_RESOURCE`, `CONTINUOUS`, `20/100/3/2/600`, dano `0.5+power/100`, alcance `32`, spin-up `40`, `getEffectiveCastTime` bruto e `RELEASE_WEAPON` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: canalização longa de metralhadora com spin-up e dano aditivo fixo. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
