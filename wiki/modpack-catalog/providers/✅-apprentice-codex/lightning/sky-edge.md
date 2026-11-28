# Sky Edge

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:sky_edge` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; a geometria de spawn e o projétil pertencem à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=80`, `manaCostPerLevel=15`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.skyedge.SkyEdge` |
| Auxiliares da mesma raiz | `SkyEdgeProjectileEntity`, `EntityRegistry.SKY_EDGE_PROJECTILE`, `DamageTypes.SKY_EDGE` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("sky_edge", SkyEdge::new)` |
| Config | `RARE`, nível 5, cooldown `8.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=500`, `spellPowerPerLevel=0`, `baseManaCost=80`, `manaCostPerLevel=15`, `castTime=30` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(DamageMultiplierKey.SKY_EDGE)` |
| Contagem | `level+3`; `+1` se `level>=maxLevel-1` e `power>=700`; `+1` se `level>=maxLevel` e `power>=900` |
| Mira | `RaycastTools.raycastFromEye` com alcance `64` e largura `1.0`; jitter `rand-0.5` em cada eixo, escalado por `inaccuracy=0.75` |
| Spawn | até `8` tentativas atrás do caster (`0.5–1.0`, raio `1.25–2.0`, ângulo `π*(1.0–1.6667)`), empurrão máximo `0.6` em passos `0.1`, fallback na posição dos olhos |
| Projétil | `standbyTicks=round(rand*5)+10`; velocidade `Mth.lerp(rand, 2.4, 2.5)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `sky_edge` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` calcula a contagem e repete o spawn uma vez por projétil; a raiz não debita custo adicional por disparo.
2. A mira é resolvida com raycast de olho de `64` blocos; o ponto de impacto recebe jitter independente por eixo multiplicado por `0.75`.
3. `pickSpawnPosition` testa até oito posições traseiras com AABB inflada `0.05`; se nenhuma for segura, usa a posição dos olhos.
4. Cada `SkyEdgeProjectileEntity` recebe dano, posição, direção normalizada, velocidade `2.4–2.5` e atraso `10–15` ticks antes de voar.
5. A liquidação de dano pertence ao projétil; o `DamageTypes.SKY_EDGE` é o tipo registrado na raiz.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade válida no raycast de olho e, depois, entidade atingida pelo projétil |
| Filtro | `CombatTools.isValidCombatTarget(e, caster)` no raycast; `resolutePartEntity` no impacto do projétil |
| Área | sem AOE declarado; alvo pontual por projétil, alcance de mira `64` |
| Dano / tipo de dano | `power/100 * SKY_EDGE`; `DamageTypes.SKY_EDGE` |
| Tempo | atraso `10–15` ticks por projétil; `castTime=30` é valor do construtor |
| Persistência | projétil em memória, sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Ocupa o nicho de salva de projéteis atrasados e levemente imprecisos, com contagem escalada por nível e poder.
- Cada projétil é efeito-filho do mesmo cast; não gera novo custo, XP ou Mastery.
- Sem invocação de criatura, cura ou área permanente (`N/A` com justificativa: fluxo de projétil).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `500 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano por projétil | `power/100 * SKY_EDGE`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Contagem | `level+3`, com dois bônus condicionais em `power>=700` e `power>=900` nos níveis altos |
| Mira / velocidade | alcance `64`, largura `1.0`, inaccuracy `0.75`; velocidade `2.4–2.5` |
| Mana | `80 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast/cast resolve alvo → calcula contagem → escolhe spawn seguro → dispara projéteis com atraso 10–15 → projétil liquida power/100*SKY_EDGE`.

## 9. Concepção de nova magia

Assinatura ocupada: volley atrasado de projéteis com contagem condicional e imprecisão controlada. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/5/8.0`, `LIGHTNING_RESOURCE`, `LONG`, `500/0/80/15/30`, dano `power/100*SKY_EDGE`, contagem `level+3` com bônus `700/900`, alcance `64`, inaccuracy `0.75`, atraso `10+round(rand*5)`, velocidade `2.4–2.5` e geometria de spawn confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: volley atrasado de projéteis com contagem condicional e imprecisão controlada. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
