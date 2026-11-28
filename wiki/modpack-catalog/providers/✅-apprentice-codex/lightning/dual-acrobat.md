# Dual Acrobat

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:dual_acrobat` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell`) |
| Interfaces | `DualAcrobatCounterSpellEvent` pertence à raiz; `DualAcrobatSmgEntity` é a entidade invocada |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=5`, `manaCostPerLevel=5`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.dualacrobat.DualAcrobat` |
| Auxiliares da mesma raiz | `DualAcrobatSmgEntity`, `DualAcrobatCounterSpellEvent`, `EntityRegistry.DUAL_ACROBAT_SMG`, `DamageTypes.DUAL_ACROBAT` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("dual_acrobat", DualAcrobat::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `12.0`, `LIGHTNING_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | <init>: `baseSpellPower=75`, `spellPowerPerLevel=65`, `baseManaCost=5`, `manaCostPerLevel=5`, `castTime=60` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(DUAL_ACROBAT)` |
| Alcance | `16` blocos |
| Reajuste | `onCastTickWithWeapon` chama `weapon.setDamage(this.getDamage(...))` a cada tick de cast |
| Conclusão | `CompleteCastTypes.RELEASE_WEAPON` |
| Evento | `DualAcrobatCounterSpellEvent` é evento provider-owned da raiz, sem hook mutador homologado |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `dual_acrobat` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCastNoWeapon` cria a SMG com dano e alcance `16` calculados no cast.
2. `onCastTickWithWeapon` reaplica o dano a cada tick de cast, preservando a dependência do poder atual.
3. `onCastCompleteWithWeapon` libera a arma em qualquer desfecho.
4. `DualAcrobatCounterSpellEvent` é um evento interno da raiz; nenhum ponto de mutação externa seguro foi demonstrado.
5. Cada disparo da SMG é efeito-filho do mesmo cast contínuo.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades válidas no caminho de tiro da SMG, até `16` blocos |
| Filtro | resolvido em `DualAcrobatSmgEntity`; a raiz não declara filtro próprio |
| Área | sem AOE; barragem contínua de tiros pontuais |
| Dano / tipo de dano | `power/100 * DUAL_ACROBAT`; `DamageTypes.DUAL_ACROBAT` |
| Tempo | `castTime=60`; dano reajustado a cada tick de cast |
| Persistência | arma em memória, liberada ao concluir |

## 5. Resultado

- Ocupa o nicho de barragem dupla contínua com dano dependente do poder vigente.
- Cada tiro é efeito-filho do mesmo cast; sem custo por tiro demonstrado na raiz.
- Sem projétil independente, cura ou área (`N/A` com justificativa: fluxo de arma invocada).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `75 + 65*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * DUAL_ACROBAT`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Alcance | `16` blocos |
| Mana | `5 + 5*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `60` ticks em `CastType.CONTINUOUS` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast CONTINUOUS cria SMG (alcance 16) → a cada tick reaplica dano power/100*DUAL_ACROBAT → conclusão RELEASE_WEAPON; evento interno não é hook homologado`.

## 9. Concepção de nova magia

Assinatura ocupada: SMG contínua com dano recalculado por tick. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/12.0`, `LIGHTNING_RESOURCE`, `CONTINUOUS`, `75/65/5/5/60`, dano `power/100*DUAL_ACROBAT`, alcance `16`, reajuste por tick e `RELEASE_WEAPON` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: SMG contínua com dano recalculado por tick. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
