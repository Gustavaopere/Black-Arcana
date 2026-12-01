# Extract

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:extract` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; o projétil e o cast data pertencem à raiz |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `0.5 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=100`, `baseManaCost=30`, `manaCostPerLevel=90`, `castTime=10`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.extract.Extract` |
| Auxiliares da mesma raiz | `Extract$ExtractCastData`, `Extract$FlaskResolution`, `ExtractPotionProjectileEntity`, `EntityRegistry.EXTRACT_POTION_PROJECTILE`, `AlchemistsFlask`, `AbstractPotionFlaskItem` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("extract", Extract::new)` |
| Config | `RARE`, nível 1, cooldown `0.5`, `NATURE_RESOURCE`, `LONG`, `allowCrafting=false`, `allowLooting=false` |
| Coeficientes | <init>: `100/100/30/90/10` |
| Gate | frasco `AlchemistsFlask` com uma dose extraível na mão principal ou secundária |
| Amplify | `max(0, floor((power-100)/100))` |
| Projétil | `shootFromRotation(caster, xRot, yRot, -20.0F, 0.5F, 1.0F)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` procura nas duas mãos um `AlchemistsFlask` com dose válida e copia mão/item para `ExtractCastData`.
2. `onServerPreCast` valida novamente o frasco e envia mensagem quando o tipo de poção armazenada exige splash forçado.
3. `onCast` cria a poção via `AbstractPotionFlaskItem.createExtractedPotionForThrow(flask, storedItem, amplify)` e instancia `ExtractPotionProjectileEntity`.
4. A dose só é consumida se `serverLevel.addFreshEntity(projectile)` aceitar o projétil.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | projétil de poção; não há raycast de entidade na raiz |
| Filtro | `canExtractOneDose` e `isSameItemSameComponents` revalidam o frasco no cast |
| Área | depende da poção gerada; a raiz não declara raio próprio |
| Dano / tipo de dano | `N/A` na raiz — o efeito pertence à poção/projétil |
| Tempo | `castTime=10`; `CastType.LONG`; cooldown declarado `0.5 s` |
| Persistência | `ExtractCastData` serializa `hand` e `storedItem`; projétil em memória |

## 5. Resultado

- Ocupa o nicho de converter uma dose de frasco alquímico em poção arremessável.
- Sem criatura, cura direta ou área permanente na raiz (`N/A` com justificativa: transformação de item e projétil).
- O consumo da dose é condicionado à aceitação do projétil pelo mundo.

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 100*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Amplify | `max(0, floor((power-100)/100))` passado para `createExtractedPotionForThrow` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana | `30 + 90*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Cooldown / cast time | `0.5 s` e `10` ticks declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Projétil | velocidade escalar `0.5`, inaccuracy `1.0`, pitch adicional `-20.0°` | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast resolve frasco preenchido → cast data fixa mão/item → cast cria poção amplificada → projétil aceito → dose consumida`.

## 9. Concepção de nova magia

Assinatura ocupada: extração de dose de frasco em projétil de poção com amplify por poder e consumo condicionado ao spawn. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `RARE/1/0.5`, `NATURE_RESOURCE`, `LONG`, `100/100/30/90/10`, gate do frasco, amplify `max(0,floor((power-100)/100))`, `shootFromRotation(...,-20.0,0.5,1.0)` e consumo condicionado confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: extração de dose de frasco em projétil de poção com amplify por poder e consumo condicionado ao spawn. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
