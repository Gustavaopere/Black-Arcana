# Compound Phial

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:compound_phial` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — não declara interface adicional; o projétil pertence à raiz |
| Escola | `SchoolRegistry.NATURE_RESOURCE` (Nature) |
| Raridade mínima declarada | `COMMON` |
| Níveis declarados | 1-10 (`setMaxLevel(10)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `1.0 s` |
| Recurso | Mana do Iron's (`baseSpellPower=100`, `spellPowerPerLevel=15`, `baseManaCost=10`, `manaCostPerLevel=4`, `castTime=10`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.compoundphial.CompoundPhial` |
| Auxiliares da mesma raiz | `CompoundPhialProjectileEntity`, `EntityRegistry.COMPOUND_PHIAL_PROJECTILE`, `DamageMultiplierKey.COMPOUND_PHIAL` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Os coeficientes abaixo são valores declarados/constantes lidos no JAR 1.0.1.1; mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host e permanecem **NÃO VERIFICADOS**. Chaves de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]` em `DamageMultiplierServerConfig`; o valor instalado não foi lido. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é config separada do servidor, não duração desta magia. Nenhum ID numérico de registry foi inferido.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("compound_phial", CompoundPhial::new)` |
| Config | `COMMON`, nível 10, cooldown `1.0`, `NATURE_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `100/15/10/4/10` |
| Dano | `(4 + 2*power/100) * DamageMultiplierServerConfig.damageMultiplier(COMPOUND_PHIAL)` |
| Raio | `1.75 + max(0, level-1)/9` |
| Projétil | `CompoundPhialProjectileEntity`; velocidade `1.0`; cor de poção randomizada |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/nature12_evidence/javap1011_nature12.txt` (142 classes, 3.126.814 bytes, EXIT=0, SHA-256 `BF1979643C026938E8CFDA7024D93631AAFA49B95BD08F850174E636BB99AAE9`). Decompilação de apoio: `scratch/nature12_sources.txt` (84 fontes Vineflower 1.12.0, 780.048 bytes, SHA-256 `E4CE3A61EEFA6B0278E496826A29D01F8F7B9C12969225FCFF2584BD77021EC9`) e `scratch/nature12_extract.txt` (3.547 linhas, 178.162 bytes, SHA-256 `19685AA5A128C22204DCCCC49BAAB6F6B77771E494110603498C15E0C1D1A251`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCast` resolve `getDamage` e `getSplashRadius`, cria um `CompoundPhialProjectileEntity` e copia dano/raio para a entidade.
2. O projétil é lançado com velocidade `1.0` e recebe cor de poção aleatória no mundo do cast.
3. `addFreshEntity` admitindo o projétil completa o efeito; o dano final é liquidado no ciclo da entidade.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | projétil e entidades atingidas no impacto |
| Filtro | `CombatTools.isValidCombatTarget` no caminho registrado do projétil; o raio de splash inclui o lançador quando aplicável |
| Área | `1.75 + max(0, level-1)/9` blocos de raio de splash |
| Dano / tipo de dano | `(4 + 2*power/100) * COMPOUND_PHIAL`; multiplicador de config declarado |
| Tempo | `castTime=10` ticks no construtor, `CastType.LONG` |
| Persistência | projétil em memória; sem NBT próprio demonstrado na raiz |

## 5. Resultado

- Ocupa o nicho de frasco explosivo de dano moderado com raio que cresce por nível.
- Um cast produz um projétil; não gera custo, XP ou Mastery adicionais.
- Sem invocação de criatura, cura ou área permanente (`N/A` com justificativa: fluxo de projétil).

## 6. Scaling e caps

| Parâmetro | Fôrmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Dano | `(4 + 2*power/100) * COMPOUND_PHIAL`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Raio | `1.75 + max(0, level-1)/9`; `1.75` no nível 1 e `2.75` no nível 10 antes de colisão | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Mana | `10 + 4*(level-1)` declarado; efetivo **NÃO VERIFICADO** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |
| Cooldown / cast time | `1.0 s` e `10` ticks declarados; efetivos **NÃO VERIFICADOS** | declarado no JAR 1.0.1.1; consumo verificado, efetivo **NÃO VERIFICADO** |

## 7. Possibilidades de perks

- **A - atributo nativo:** parâmetros respondem a `getSpellPower`, nível e config declarados pelo host; valores efetivos dependem do ambiente instalado.
- **B - callback verificado:** os métodos citados são call sites internos da raiz/auxiliares, não hook externo de mutação homologado.
- **C - adapter condicionado:** qualquer mudança de dano, geometria, custo ou agendamento exigiria substituir a raiz/auxiliares com risco de duplicar efeitos. **CONDICIONADO**.
- **D - sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast/cast calcula dano e raio → cria projétil com velocidade 1.0 → impacto resolve dano de splash com COMPOUND_PHIAL`.

## 9. Concepção de nova magia

Assinatura ocupada: frasco de póção composto com projétil de splash cujo raio escala por nível. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `COMMON/10/1.0`, `NATURE_RESOURCE`, `LONG`, `100/15/10/4/10`, dano `(4+2*power/100)*COMPOUND_PHIAL`, raio `1.75+max(0,level-1)/9` e velocidade `1.0` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; o recorte SHA-exato cobre apenas as doze raízes Nature com ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex - resumo operacional

Assinatura ocupada: frasco de póção composto com projétil de splash cujo raio escala por nível. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
