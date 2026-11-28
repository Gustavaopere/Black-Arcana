# Earth Forge

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:earth_forge` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`, `ICraftsmansDelightAffectedSpell` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `1.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=0`, `baseManaCost=20`, `manaCostPerLevel=0`, `castTime=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.earthforge.EarthForge` |
| Auxiliares da mesma raiz | `EarthForge$EarthForgeCastData`, `EarthForge$PlacementPlan`, `EarthForgePlacementRules`, `EarthForgeJob`, `EarthForgeJobManager` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("earth_forge", EarthForge::new)` |
| Config | `UNCOMMON`, nível 1, cooldown `1.0`, `NATURE_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | <init>: `100/0/20/0/0` |
| Alcance | `8*power/100` blocos |
| Raio de colocação | `max(1, 1+floor(power/100))`; Shift força `1` |
| Job | `EarthForgeJob`: centro primeiro, depois alvos aleatórios a cada 2 ticks |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` resolve face/bloco válidos, centro, raio e posições permitidas por `EarthForgePlacementRules.canReplaceWithDirt(...)`.
2. O plano serializa centro, direção do efeito e raio em `EarthForgeCastData`.
3. `onCast` reconstrói o plano contra o estado atual do mundo e submete `EarthForgeJob` ao manager; não confia cegamente na lista pré-calculada.
4. O job espera 2 ticks, coloca o centro e depois substitui posições aleatórias por `Blocks.DIRT`, revalidando cada state.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | bloco/face validada por `BlockTargetingHelper.getValidatedPendingTarget` |
| Filtro | `EarthForgePlacementRules.canReplaceWithDirt` no planejamento e novamente no job |
| Área | raio `max(1, 1+floor(power/100))`, ou `1` com Shift |
| Dano / tipo de dano | `N/A` — efeito de colocação de terra, não dano |
| Tempo | `castTime=0`; `CastType.INSTANT`; job escalonado em passos de 2 ticks |
| Persistência | plano em `EarthForgeCastData`; alterações de bloco são efeito no mundo |

## 5. Resultado

- Ocupa o nicho de conversão localizada de blocos substituíveis em terra.
- O centro é sempre o primeiro bloco do job; os demais são processados em ordem aleatória determinística por tempo de jogo e centro.
- Sem criatura, dano ou cura (`N/A` com justificativa: job de colocação de blocos).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Alcance | `8*power/100` blocos para targeting | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Raio | `max(1, 1+floor(power/100))`; Shift **1** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `20 + 0*(level-1)` e `1.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Job | `nextPlaceGameTime = currentGameTime + 2L`, repetido após cada colocação | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast valida bloco/face e serializa plano → cast reconstrói plano → job coloca centro → job substitui alvos elegíveis por terra a cada 2 ticks`.

## 9. Concepção de nova magia

Assinatura ocupada: forge instantânea de terra com plano validado, modo de um bloco via Shift e job escalonado. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/1/1.0`, `NATURE_RESOURCE`, `INSTANT`, `100/0/20/0/0`, alcance `8*power/100`, raio `max(1,1+floor(power/100))`, Shift=`1` e job de 2 ticks confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: forge instantânea de terra com plano validado, modo de um bloco via Shift e job escalonado. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
