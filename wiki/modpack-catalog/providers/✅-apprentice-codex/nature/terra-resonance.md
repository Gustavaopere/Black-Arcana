# Terra Resonance

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:terra_resonance` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockHitTargetingSpell` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `10.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=12`, `spellPowerPerLevel=8`, `baseManaCost=80`, `manaCostPerLevel=10`, `castTime=30`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.terraresonance.TerraResonance` |
| Auxiliares da mesma raiz | `BlockTargetData`, `BlockTargetingHelper`, `TerraResonanceSearch`, `TerraResonanceJobManager`, `Blocks.TERRA_RESONANCE_TARGETS` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("terra_resonance", TerraResonance::new)` |
| Config | `RARE`, nível 3, cooldown `10.0`, `NATURE_RESOURCE`, `LONG` |
| Coeficientes | <init>: `12/8/80/10/30` |
| Targeting | `getClientBlockTargetingRange()=8.0`, com validação de distância da AABB do bloco |
| Tamanho | `min(36+round(power),127)`, normalizado para ímpar |
| Busca | caixa centrada no bloco com extensão total `range` para dentro da face; `1024` candidatos mais próximos |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` valida bloco e face pendentes dentro de `8.0` e serializa `BlockTargetData`.
2. `onServerPreCast` e `onCast` iniciam o par de pulsos; `onCast` também inicia a busca no servidor.
3. `TerraResonanceSearch` percorre chunks carregados e seções não vazias, filtrando `Blocks.TERRA_RESONANCE_TARGETS`.
4. O job usa orçamento de `40000` blocos/tick em fatias de `4000`; pulsos em `t0` e `t+5`, resultado em `>=t+60`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | bloco/face validada e alvos de `TERRA_RESONANCE_TARGETS` na caixa de busca |
| Filtro | chunks carregados, seções não vazias, tag de alvo e distanceSqr contra o âncora |
| Área | caixa de lado `range` centrada no bloco, estendida `range-1` para dentro da face; `range` ímpar ≤127 |
| Dano / tipo de dano | `N/A` na raiz — revelação/ressonância, não dano direto |
| Tempo | `castTime=30`; `CastType.LONG`; pulsos `t0`/`t+5`, resultado `>=t+60` |
| Persistência | `BlockTargetData` em cast data; job de busca em memória |

## 5. Resultado

- Ocupa o nicho de sondagem temporária de alvos de terra a partir de uma face escolhida.
- A busca e os pulsos pertencem ao job/manager; a raiz apenas valida o alvo e inicia o trabalho.
- Sem dano, cura ou criatura (`N/A` com justificativa: varredura de blocos).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `12 + 8*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Tamanho da caixa | `min(36+round(power),127)`; par é promovido a ímpar | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Orçamento | `40000` blocos/tick em fatias de `4000` no job | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Retenção | `1024` candidatos mais próximos pelo `distanceSqr` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `80 + 10*(level-1)` e `10.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast valida bloco/face → cast dispara pulsos e busca → job varre chunks carregados com orçamento → mantém 1024 alvos mais próximos → resultado após pelo menos 60 ticks`.

## 9. Concepção de nova magia

Assinatura ocupada: ressonância de terreno com caixa ímpar centrada na face, pulsos duplos e busca orçamentada em chunks carregados. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/3/10.0`, `NATURE_RESOURCE`, `LONG`, `12/8/80/10/30`, targeting `8`, tamanho `min(36+round(power),127)` ímpar, caixa estendida para dentro da face, `1024` alvos, orçamento `40000`/tick em fatias `4000` e janela `t0`/`t+5`/`>=t+60` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: ressonância de terreno com caixa ímpar centrada na face, pulsos duplos e busca orçamentada em chunks carregados. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
