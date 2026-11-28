# Heavenly Fist

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:heavenly_fist` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `ICraftsmansDelightAffectedSpell` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `20.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=80`, `manaCostPerLevel=20`, `castTime=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.heavenlyfist.HeavenlyFist` |
| Auxiliares da mesma raiz | `HeavenlyFistFistEntity`, `HeavenlyFistPressingProcessor`, `HeavenlyFistCrystalHarvestProcessor`, `EntityRegistry.HEAVENLY_FIST_FIST`, `DamageMultiplierKey.HEAVENLY_FIST` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("heavenly_fist", HeavenlyFist::new)` |
| Config | `RARE`, nível 3, cooldown `20.0`, `NATURE_RESOURCE`, `INSTANT` |
| Coeficientes | <init>: `100/50/80/20/0` |
| Dano | `(4 + 6*power/100)*HEAVENLY_FIST` |
| Raio | `2.5 + 2*power/100` blocos |
| Capacidade de processamento | `floor(8*power/100)`, com bônus opcional de `CraftsmansDelight` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` exige um alvo resolvido em servidor; sem alvo envia mensagem de erro.
2. `resolveTarget` faz raycast de olho até `32`, com AABB de entidade inflada `0.3`, e prioriza alvo de combate.
3. Se o processamento estiver disponível, um `ItemEntity` no raycast é o próximo alvo; por fim, usa bloco adjacente ao impacto.
4. `onCast` cria `HeavenlyFistFistEntity` no centro do alvo com dano, raio e capacidade de processamento calculados.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade de combate, item processável ou bloco adjacente ao impacto |
| Filtro | `CombatTools.isValidCombatTarget`, `resolutePartEntity`, `HeavenlyFistPressingProcessor.canProcessItems()` |
| Área | raio `2.5 + 2*power/100` na entidade punho |
| Dano / tipo de dano | `(4 + 6*power/100)*HEAVENLY_FIST`; multiplicador de config declarado |
| Tempo | `castTime=0`; `CastType.INSTANT`; liquidação e processamento na entidade |
| Persistência | entidade punho em memória; sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Ocupa o nicho de golpe instantâneo com prioridade de alvo e processamento de itens.
- A liquidação de dano e o processamento pertencem à entidade punho; a raiz apenas resolve e parametriza.
- Sem cura, invocação persistente ou área permanente (`N/A` com justificativa: golpe instantâneo).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Dano | `(4 + 6*power/100)*HEAVENLY_FIST`; instalado **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Raio | `2.5 + 2*power/100` blocos | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Capacidade | `floor(8*power/100)`; `CraftsmansDelight.applyProcessSpeedBonus` opcional | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana / cooldown | `80 + 20*(level-1)` e `20.0 s` declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast resolve alvo → raycast de olho até 32 prioriza combate, item e bloco adjacente → cast cria punho com dano/raio/capacidade → entidade aplica dano e processa itens`.

## 9. Concepção de nova magia

Assinatura ocupada: punho celestial instantâneo com prioridade de alvo, processamento de itens e raio escalado por poder. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/3/20.0`, `NATURE_RESOURCE`, `INSTANT`, `100/50/80/20/0`, dano `(4+6*power/100)*HEAVENLY_FIST`, raio `2.5+2*power/100`, capacidade `floor(8*power/100)`, raycast `32` e inflação `0.3` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: punho celestial instantâneo com prioridade de alvo, processamento de itens e raio escalado por poder. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
