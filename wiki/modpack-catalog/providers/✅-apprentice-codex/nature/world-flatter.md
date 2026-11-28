# World Flatter

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:world_flatter` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockHitTargetingSpell`, `ICraftsmansDelightAffectedSpell` via `AbstractSummonWeaponSpell<WorldFlatterDrillEntity>` |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1-3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `20.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=10`, `manaCostPerLevel=5`, `castTime=200`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.worldflatter.WorldFlatter` |
| Auxiliares da mesma raiz | `WorldFlatterDrillEntity`, `EntityRegistry.WORLD_FLATTER_DRILL`, `CraftsmansDelight`, `DamageMultiplierKey.WORLD_FLATTER` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("world_flatter", WorldFlatter::new)` |
| Config | `RARE`, nível 3, cooldown `20.0`, `NATURE_RESOURCE`, `CONTINUOUS` |
| Coeficientes | <init>: `100/50/10/5/200` |
| Dano | `(3 + 2*power/100)*WORLD_FLATTER` |
| Alcances | bloco `8.0`; entidade `8 + 4*power/100` |
| Armadura / quebra | `min(3,max(0,floor(power/200)))+1` × 20%; quebra `4*power/100`, melhor tempo `round(90/speed)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCastNoWeapon` cria a broca com dano, amplificador de penetração e velocidade de quebra.
2. `onCastTickWithWeapon` reaplica mobilidade e atualiza o alvo: entidade por raycast ou bloco pendente ignoring range.
3. A broca usa ferramenta fictícia de ferro ou netherita conforme `CraftsmansDelight` e herda encantamentos da mão principal.
4. O dano e a quebra de blocos são liquidados pela entidade, não pela raiz.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade de combate por raycast ou bloco válido no cliente |
| Filtro | `CombatTools.isValidCombatTarget`; bloco validado por `BlockTargetingHelper.getPendingHitTargetIgnoringRange` |
| Área | alcance de entidade `8 + 4*power/100`; targeting de bloco `8.0` |
| Dano / tipo de dano | `(3 + 2*power/100)*WORLD_FLATTER`; penetração até `80%` |
| Tempo | `castTime=200`; `CastType.CONTINUOUS`; melhor tempo de quebra `round(90/speed)` |
| Persistência | arma invocada em memória; sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Ocupa o nicho de broca canalizada que perfura entidades e acelera quebra de blocos.
- A penetração de armadura é amplificador passado à entidade; o multiplicador de dano permanece config do servidor.
- Sem cura, criatura persistente ou área permanente (`N/A` com justificativa: arma invocada).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Dano | `(3 + 2*power/100)*WORLD_FLATTER`; instalado **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Alcance de entidade | `8 + 4*power/100` blocos | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Penetração | `(min(3,max(0,floor(power/200)))+1)*20%` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Quebra | `4*power/100`, com bônus opcional de `CraftsmansDelight`; melhor tempo `round(90/speed)` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast cria broca com dano/penetração/velocidade → tick atualiza entidade ou bloco alvo → entidade liquida dano com penetração e quebra blocos com ferramenta fictícia`.

## 9. Concepção de nova magia

Assinatura ocupada: broca contínua com penetração de armadura escalada por poder e ferramenta fictícia adaptada a Craftsmans Delight. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/3/20.0`, `NATURE_RESOURCE`, `CONTINUOUS`, `100/50/10/5/200`, dano `(3+2*power/100)*WORLD_FLATTER`, alcance entidade `8+4*power/100`, penetração `(min(3,max(0,floor(power/200)))+1)*20`, quebra `4*power/100` e melhor tempo `round(90/speed)` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: broca contínua com penetração de armadura escalada por poder e ferramenta fictícia adaptada a Craftsmans Delight. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
