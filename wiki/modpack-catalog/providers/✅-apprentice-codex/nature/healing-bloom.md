# Healing Bloom

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:healing_bloom` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`, `IClientBlockTargetCaptureSpell`, `IClientPlacementPreviewSpell` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `300.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=100`, `baseManaCost=100`, `manaCostPerLevel=20`, `castTime=50`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.healingbloom.HealingBloom` |
| Auxiliares da mesma raiz | `HealingBloom$HealingBloomCastData`, `HealingBloomEntity`, `HealingBloomManager`, `HealingBloomPlacementHelper`, `HealingBloomLightBlock`, `EntityRegistry.HEALING_BLOOM` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("healing_bloom", HealingBloom::new)` |
| Config | `RARE`, nível 3, cooldown `300.0`, `NATURE_RESOURCE`, `LONG` |
| Coeficientes | <init>: `100/100/100/20/50` |
| Vida da flor | `round(20*power/100)` |
| Alcance do efeito | `min(16, round(4*power/100))`; targeting `8` |
| Fruto | `max(600, round(1200*(4-power/100)))` ticks |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` resolve a colocação no servidor e bloqueia uma segunda flor salvo Shift com flor já gerenciada.
2. O `HealingBloomCastData` guarda posição e `forceReplace`; a mensagem de substituição é enviada quando aplicável.
3. `onCast` restaura o plano ou o resolve novamente, cria `HealingBloomEntity`, ajusta owner/âncora/alcance/vida/intervalo e registra no manager.
4. A flor fornece frutos de cura no intervalo calculado; o manager mantém uma flor por jogador e permite substituição forçada.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | bloco/coluna válida capturada por `HealingBloomPlacementHelper` |
| Filtro | colocação válida no servidor; uma flor por `ServerPlayer` salvo `forceReplace` via Shift |
| Área | efeito em `min(16, round(4*power/100))` blocos a partir da flor |
| Dano / tipo de dano | `N/A` — cura por fruto, não dano |
| Tempo | `castTime=50`; `CastType.LONG`; intervalo de fruto `max(600, round(1200*(4-power/100)))` ticks |
| Persistência | entidade e manager por jogador; bloco de luz auxiliar pertence à mesma raiz |

## 5. Resultado

- Ocupa o nicho de flor posicionada que produz frutos de cura periódicos.
- O efeito de cura pertence à entidade da flor; a raiz calcula parâmetros e gerencia o ciclo de vida.
- Sem dano, projétil ou área permanente além da própria entidade (`N/A` com justificativa: flora de cura).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 100*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Vida | `round(20*power/100)` no `HealingBloomEntity` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Alcance | `min(16, round(4*power/100))`; targeting fixo `8` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Intervalo de fruto | `max(600, round(1200*(4-power/100)))` ticks | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `100 + 20*(level-1)` e `300.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast valida posição e unicidade → cast data fixa posição/substituição → cast cria flor com vida/alcance/intervalo → manager mantém uma flor por jogador → entidade gera frutos curativos`.

## 9. Concepção de nova magia

Assinatura ocupada: flor de cura posicionada com frutos periódicos, uma por jogador e substituição explícita via Shift. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/3/300.0`, `NATURE_RESOURCE`, `LONG`, `100/100/100/20/50`, vida `round(20*power/100)`, alcance `min(16,round(4*power/100))`, targeting `8`, intervalo `max(600,round(1200*(4-power/100)))` e gate de uma flor por jogador confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: flor de cura posicionada com frutos periódicos, uma por jogador e substituição explícita via Shift. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
