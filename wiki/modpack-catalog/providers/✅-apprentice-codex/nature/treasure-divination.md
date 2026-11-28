# Treasure Divination

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:treasure_divination` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; o resultado de scan é mensagem no próprio cast tick |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `30.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=400`, `spellPowerPerLevel=400`, `baseManaCost=20`, `manaCostPerLevel=0`, `castTime=600`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.treasuredivination.TreasureDivination` |
| Auxiliares da mesma raiz | `TreasureDivination$ScanResult`, `Blocks.TREASURE_DIVINATION_TARGETS`, `LootrTreasureDivinationCompatBridge`, `EffectRegistry.CASTING_MOBILITY` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("treasure_divination", TreasureDivination::new)` |
| Config | `EPIC`, nível 3, cooldown `30.0`, `NATURE_RESOURCE`, `CONTINUOUS` |
| Coeficientes | <init>: `400/400/20/0/600` |
| Alcance | `clamp(floor(power/100), 0, 32)` |
| Intervalo | scan a cada `20` ticks |
| Limite | `64` alvos; distância de Manhattan; `tooNoisy` cancela o cast |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onServerCastTick` aplica mobilidade e só varre quando o tick de cast é múltiplo de `20`.
2. `scanNearestTreasure` limita chunks e Y ao alcance, ignora chunks não carregados e seções somente ar.
3. Cada bloco de `TREASURE_DIVINATION_TARGETS` não ignorado é contado; acima de `64` o scan retorna sobrecarga.
4. O melhor alvo usa distância de Manhattan; `tooNoisy` chama `MagicTools.cancelCasting(serverPlayer, true)`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | bloco de `TREASURE_DIVINATION_TARGETS` mais próximo por Manhattan |
| Filtro | chunks carregados, seções não vazias, limites de alcance/Y e ponte Lootr |
| Área | caixa cúbica de raio `range` em torno de `entity.blockPosition()` |
| Dano / tipo de dano | `N/A` — scan informativo, não dano |
| Tempo | `castTime=600`; `CastType.CONTINUOUS`; scan a cada `20` ticks |
| Persistência | sem entidade persistente; apenas mensagens e efeito de mobilidade |

## 5. Resultado

- Ocupa o nicho de adivinhação contínua do baú/tesouro mais próximo dentro de um raio limitado.
- O resultado é enviado ao jogador; nenhum item é criado ou movido pela raiz.
- Sem dano, cura ou criatura (`N/A` com justificativa: varredura informativa).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `400 + 400*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Alcance | `max(0, min(32, floor(power/100)))` blocos | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Limite de alvos | `64`; acima disso o scan é considerado sobrecarregado | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Intervalo | `20` ticks entre scans | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `20 + 0*(level-1)` e `30.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`tick de cast a cada 20 ticks → varre chunks carregados até 32 blocos → filtra TREASURE_DIVINATION_TARGETS → escolhe menor distância de Manhattan → mensagem ou cancelamento quando tooNoisy`.

## 9. Concepção de nova magia

Assinatura ocupada: adivinhação de tesouro por scan cúbico limitado, ranqueamento por Manhattan e cancelamento por ruído. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/3/30.0`, `NATURE_RESOURCE`, `CONTINUOUS`, `400/400/20/0/600`, alcance `clamp(floor(power/100),0,32)`, intervalo `20`, limite `64`, Manhattan e cancelamento `tooNoisy` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: adivinhação de tesouro por scan cúbico limitado, ranqueamento por Manhattan e cancelamento por ruído. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
