# Harvest Moon

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:harvest_moon` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; o coletor e o job pertencem à raiz |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1-4 (`setMaxLevel(4)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `20.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=12`, `spellPowerPerLevel=12`, `baseManaCost=60`, `manaCostPerLevel=20`, `castTime=50`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.harvestmoon.HarvestMoon` |
| Auxiliares da mesma raiz | `HarvestMoonTargetCollector`, `HarvestMoonAction`, `HarvestMoonJob`, `HarvestMoonJobManager`, `CraftsmansDelight` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("harvest_moon", HarvestMoon::new)` |
| Config | `UNCOMMON`, nível 4, cooldown `20.0`, `NATURE_RESOURCE`, `LONG` |
| Coeficientes | <init>: `12/12/60/20/50` |
| Alcance | `8*power/10`, com piso inteiro `1` no cast |
| Orçamento | `32` ações/tick no `HarvestMoonJob` |
| Ovelhas | AABB `x±range`, `y-1..y+4`, `z±range`, somente com `CraftsmansDelight` equipado |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` calcula `max(1, floor(8*power/10))` e chama `HarvestMoonTargetCollector.collect(...)`.
2. Com `CraftsmansDelight` equipado, ovelhas na AABB delimitada também entram na fila de tosquia.
3. Se houver ações, um `HarvestMoonJob` é submetido com cópia da ferramenta da mão principal e orçamento `32`.
4. O job processa ovelhas e ações até esgotar o orçamento; a conclusão ocorre quando ambas as filas esvaziam ou o iniciador deixa de ser válido.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | cultivos maduros, blocos colhíveis e ovelhas tosquiáveis na caixa limitada |
| Filtro | `HARVEST_MOON_DENYLIST`, dedupe de posição, limites de mundo e regras de `HarvestMoonAction` |
| Área | X/Z `origin±range`; Y `origin.y-1..origin.y+3` para blocos; AABB separada para ovelhas |
| Dano / tipo de dano | `N/A` — colheita e tosquia, não dano |
| Tempo | `castTime=50`; `CastType.LONG`; job em até `32` ações por tick |
| Persistência | job em memória; itens coletados são movidos para a posição do iniciador |

## 5. Resultado

- Ocupa o nicho de colheita em lote com orçamento por tick e suporte opcional à tosquia.
- A execução pertence ao job; a raiz apenas coleta alvos e submete o trabalho.
- Sem dano, cura direta ou área permanente (`N/A` com justificativa: job de colheita).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `12 + 12*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Alcance | `8*power/10`, com `max(1, floor(...))` no consumidor do cast | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Orçamento | `32` ações/tick no job (piso `max(1,32)` no construtor) | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `60 + 20*(level-1)` e `20.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Bônus de Craftsmans Delight | apenas mobilidade de cast; bônus de quebra/processamento desativados (`false`) | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast calcula alcance → coletor enumera blocos e ovelhas elegíveis → job submetido com ferramenta copiada → job processa até 32 ações/tick → drops movidos ao iniciador`.

## 9. Concepção de nova magia

Assinatura ocupada: colheita lunar em lote com varredura limitada, orçamento por tick e tosquia condicionada a Craftsmans Delight. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/4/20.0`, `NATURE_RESOURCE`, `LONG`, `12/12/60/20/50`, alcance `8*power/10`, piso `1`, orçamento `32`, caixa Y `origin.y-1..origin.y+3` e AABB de ovelhas com Craftsmans Delight confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: colheita lunar em lote com varredura limitada, orçamento por tick e tosquia condicionada a Craftsmans Delight. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
