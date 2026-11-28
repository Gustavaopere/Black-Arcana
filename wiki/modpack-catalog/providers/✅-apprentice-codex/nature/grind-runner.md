# Grind Runner

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:grind_runner` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `ICraftsmansDelightAffectedSpell` via `AbstractSummonWeaponSpell<GrindRunnerWheelEntity>` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `20.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=20`, `manaCostPerLevel=5`, `castTime=100`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.grindrunner.GrindRunner` |
| Auxiliares da mesma raiz | `GrindRunnerWheelEntity`, `EntityRegistry.GRIND_RUNNER_WHEEL`, `CraftsmansDelight`, `RaycastTools` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("grind_runner", GrindRunner::new)` |
| Config | `RARE`, nível 3, cooldown `20.0`, `NATURE_RESOURCE`, `CONTINUOUS` |
| Coeficientes | <init>: `100/50/20/5/100` |
| Dano | `2*power/100*GRIND_RUNNER` |
| Processamento | `8*power/100` itens/s, com bônus opcional de `CraftsmansDelight` |
| Sustentação | `min(30, castTicks/2)` ticks após a conclusão do cast |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` exige solo válido até 4 blocos abaixo da posição de invocação.
2. `onCastNoWeapon` cria a roda com dano, velocidade de processamento e velocidade de lançamento `0.9+0.05*power/100`.
3. `onCastCompleteWithWeapon` calcula `min(30, (castDuration-castDurationRemaining)/2)` ticks de sustentação e libera a arma.
4. A roda processa itens a cada 10 ticks com orçamento acumulado `max(0, grindItemPerSecond/2)` e ordena itens por distância.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades no caminho da roda e itens processáveis a cada 10 ticks |
| Filtro | `CombatTools.isValidCombatTarget` para entidades; processamento limitado pelo orçamento da roda |
| Área | dano encaixado a cada 2 ticks com raio axial `1.1` e raio lateral `0.3` |
| Dano / tipo de dano | `2*power/100*GRIND_RUNNER`; multiplicador de config declarado |
| Tempo | `castTime=100`; `CastType.CONTINUOUS`; processamento a cada 10 ticks |
| Persistência | arma invocada em memória; sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Ocupa o nicho de roda canalizada que processa itens e causa dano por contato.
- O processamento e o dano pertencem à entidade; a raiz fornece parâmetros e a sustentação final.
- Sem cura, criatura persistente ou área permanente (`N/A` com justificativa: arma invocada).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Dano | `2*power/100*GRIND_RUNNER`; instalado **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Itens/s | `8*power/100`, opcionalmente amplificado por `CraftsmansDelight.applyProcessSpeedBonus` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Velocidade de lançamento | `0.9 + 0.05*power/100` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `20 + 5*(level-1)` e `20.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast valida solo → cast cria roda com dano/processamento/velocidade → ticks canalizados atualizam mobilidade → conclusão fixa sustentação ≤30 ticks → roda processa itens e aplica dano por contato`.

## 9. Concepção de nova magia

Assinatura ocupada: roda de moer canalizada com processamento por segundo, sustentação limitada e dano de contato. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/3/20.0`, `NATURE_RESOURCE`, `CONTINUOUS`, `100/50/20/5/100`, dano `2*power/100*GRIND_RUNNER`, `8*power/100` itens/s, velocidade `0.9+0.05*power/100`, solo até 4 blocos, sustentação `min(30,castTicks/2)` e janela de processamento de 10 ticks confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: roda de moer canalizada com processamento por segundo, sustentação limitada e dano de contato. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
