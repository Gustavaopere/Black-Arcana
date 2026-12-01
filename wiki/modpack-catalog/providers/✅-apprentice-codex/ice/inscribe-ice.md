# Inscribe Ice

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:inscribe_ice` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; `FixedLaunchGeometry`, jobs, dagger e burst pertencem à raiz |
| Escola | `SchoolRegistry.ICE_RESOURCE` (Ice) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `2.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=30`, `manaCostPerLevel=15`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.inscribeice.InscribeIce` |
| Auxiliares da mesma raiz | `InscribeIce$FixedLaunchGeometry`, `InscribeIceDaggerThrowJob`, `InscribeIceDaggerThrowJobManager`, `InscribeIceDaggerEntity`, `InscribeIceBurst`, `effect.NotchedFrozenEffect`, `EffectRegistry.NOTCHED_FROZEN`, `DamageTypes.INSCRIBE_ICE`, `DamageTypes.INSCRIBE_ICE_BURST` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("inscribe_ice", InscribeIce::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `2.0`, `ICE_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=30`, `baseManaCost=30`, `manaCostPerLevel=15`, `castTime=0` |
| Dagger | `(1 + 2*power/100) * INSCRIBE_ICE`, consumida por `InscribeIceDaggerEntity` |
| Burst | `12*power/100 * INSCRIBE_ICE` com `DamageTypes.INSCRIBE_ICE_BURST` |
| Contagem | `round(3*power/100)`, forçada a ímpar |
| Arco | `clamp(60 + (count-3)*10, 60, 120)` graus |
| Disparo | buckets `1/2/3` em `createReleaseBuckets`; `MAX_RELEASE_TICKS=3` declarado sem leitura demonstrada; jitter de posição `0.12/0.12/0.05` e de velocidade `0.08` |
| Projétil | `SPEED=1.68`, `LIFE_TICKS=100`, graça de colisão `4` ticks, `AntiMagicSusceptible` |
| Burst/chain | AABB `±2.5`, `CHAIN_DAMAGE_MULTIPLIER=0.5`, `NotchedFrozen` `300` ticks / amp máx. `1`, `Player` excluído em candidatos secundários |

Bytecode: scratch/ice3_evidence/javap1011_ice3.txt (`javap -classpath <JAR> -p -s -c`, 32 classes, 734.130 bytes, EXIT=0, SHA-256 `E0D702021ECD09375BF4B6A47008BC92DECE3EDB7B88F6C4C5A8381AF025D9AD`, SHA-1 `8BACC9A01FD090D3215AD818EAB27E59C6C28849`). Decompilação de apoio: scratch/ice3_sources.txt (fontes Vineflower 1.12.0 das três raízes e auxiliares, 3.664 linhas, 172.733 bytes, EXIT=0, SHA-256 `CEC63CE934C8CC34A7F4B2DC9EBB5C5B2DB852A0C8FC53D37A5CADD9168E55A1`, SHA-1 `985C4A7AB623459EB6193DA11352DA09615AD9CA`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` congela a geometria em `InscribeIce$FixedLaunchGeometry` porque o contexto remoto de owner só vive dentro do cast.
2. Cria `InscribeIceDaggerThrowJob` e executa um tick imediato; os remanescentes são submetidos a `InscribeIceDaggerThrowJobManager`.
3. `releaseBucket` distribui os disparos por até `3` ticks, aplicando jitter de posição e velocidade antes de spawnar `InscribeIceDaggerEntity`.
4. A dagger ignora colisão de bloco nos primeiros `4` ticks, usa `SPEED=1.68`, vive `100` ticks, resolve entidades multiparte e filtra alvos com `CombatTools.isValidCombatTarget`.
5. No impacto, aplica `(1+2*power/100)*INSCRIBE_ICE` com `DamageTypes.INSCRIBE_ICE` e avança `EffectRegistry.NOTCHED_FROZEN`. A primeira aplicação dá amp `0`, a segunda amp `1` e a terceira dispara o burst.
6. `InscribeIceBurst.burst` remove a marca na origem, cria AABB `±2.5`, liquida `12*power/100*INSCRIBE_ICE` via `DamageTypes.INSCRIBE_ICE_BURST` com `NO_KNOCKBACK` e deduplica IDs.
7. `burstChain` só encadeia após dano bem-sucedido em alvo ainda marcado; players são excluídos e o dano encadeado é `0.5` do burst original.
8. O job completa ao esgotar os buckets, quando o caster deixa de ser válido ou quando `gameTime > creationGameTime + 3`; o manager remove jobs completos no tick de level. A dagger implementa `AntiMagicSusceptible`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades válidas atingidas pelas daggers; depois portadores de `NotchedFrozen` no AABB do burst |
| Filtro | `CombatTools.resolutePartEntity`/`isValidCombatTarget`; `Player` excluído em candidatos de burst secundário |
| Área | leque de `60–120` graus; burst AABB `±2.5` (5×5×5) |
| Dano / tipo de dano | dagger `INSCRIBE_ICE`; burst `INSCRIBE_ICE_BURST`; `NO_KNOCKBACK` |
| Tempo | dagger vida `100` ticks; marca `300` ticks; burst imediato no terceiro processo |
| Persistência | mob effect no alvo; job em memória por level, sem estado salvo próprio do job |

## 5. Resultado

- Ocupa o nicho de leque de daggers, marca acumulativa, burst no terceiro acerto e propagação limitada.
- Cada dagger e cada burst encadeado são efeitos-filho do mesmo cast; não geram novo custo, XP ou Mastery.
- `NotchedFrozenEffect` é provider-owned e não é canal de Corruption/Strain do Black Arcana.
- Sem invocação persistente, cura ou área permanente (`N/A` com justificativa: fluxo de projétil + efeito + burst).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 30*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dagger damage | `(1 + 2*power/100) * INSCRIBE_ICE`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Burst damage | `12*power/100 * INSCRIBE_ICE`; tipo `INSCRIBE_ICE_BURST`; instalado **NÃO VERIFICADO** |
| Projéteis | `round(3*power/100)` forçado a ímpar; arco `clamp(60+(count-3)*10,60,120)` |
| Chain | `0.5 * burstDamage`, com dedupe por ID e exclusão de `Player` |
| Mana | `30 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `2.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** dano, contagem e arco respondem a `getSpellPower`; valores reais dependem do host/config.
- **B — callback verificado:** `releaseBucket`, `onHitEntity`, `burst` e `burstChain` são call sites internos, não hook mutador externo seguro.
- **C — adapter condicionado:** alterar contagem, arco ou propagação exigiria substituir raiz/job/burst com risco de duplicar dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para transformar o leque em AOE ou mudar a cadeia por perk. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`onCast congela geometria → job divide disparos em 3 ticks → dagger aplica marca → terceira aplicação chama burst → burstChain propaga 50% com dedupe`.

## 9. Concepção de nova magia

Assinatura ocupada: marcador de três acertos com burst em cadeia limitada. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/2.0`, `ICE_RESOURCE`, `INSTANT`, `100/30/30/15/0`, fórmulas de dagger/burst/count/arco, jitter, `SPEED`, `LIFE_TICKS`, graça `4`, AABB `±2.5`, `0.5`, `NotchedFrozen` `300/1`, exclusão de `Player` e `NO_KNOCKBACK` confirmados no artefato 1.0.1.1.
- ✅ `AntiMagicSusceptible` confirmado em `InscribeIceDaggerEntity`; registry ID textual `inscribe_ice` confirmado.
- ⚠️ multiplicador instalado, mana/cooldown/poder efetivos e colisão real em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, disparo real, cadeia real ou PvP.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: marcador de três acertos com burst em cadeia limitada. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
