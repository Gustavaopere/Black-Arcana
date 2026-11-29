# Sacred Arrow

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:sacred_arrow` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — cast data, entidade, renderer e efeito pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1–10 (`setMaxLevel(10)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=40`, `manaCostPerLevel=10`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.sacredarrow.SacredArrow` |
| Auxiliares da mesma raiz | `SacredArrowCastData`, `SacredArrowEntity`, `SacredArrowRenderer`, `EffectRegistry.SACRED_SIGN`, `EntityRegistry.SACRED_ARROW`, `DamageMultiplierKey.SACRED_ARROW` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("sacred_arrow", SacredArrow::new)` |
| Config | `RARE`, nível 10, cooldown `8.0`, `HOLY_RESOURCE`, `CastType.LONG` |
| Coeficientes | `<init>`: `baseSpellPower=800`, `spellPowerPerLevel=150`, `baseManaCost=40`, `manaCostPerLevel=10`, `castTime=20` |
| Dano | `getSpellPower/100 * damageMultiplier(SACRED_ARROW)` |
| Penetração | multiplicador `0.25` no dano de acerto não primário quando `chasing` |
| Duração | `getDuration()=300` ticks do efeito `SACRED_SIGN` |
| Seleção | AABB `inflate(48.0)`, `dot>=0.4999999`, exige `SACRED_SIGN` ou `GUIDING_BOLT`; desempate `distanceToSqr` e `getId()` |
| Entidade | `SPEED=2.0`, `LIFETIME=200`; `TARGET_HALF_ANGLE_COS=0.5` confirmado em `-constants` |
| Homing | `6 + 24*min(tickCount/20,1)` graus quando não chasing; expira `tickCount+60` ao perder alvo |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `sacred_arrow` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. No pré-cast servidor, `selectTarget` escolhe o alvo mais próximo dentro de `48` blocos que esteja marcado e no cone frontal.
2. `SacredArrowCastData` guarda o UUID; na conclusão, a raiz recupera a entidade e cria `SacredArrowEntity`.
3. A seta nasce em `eye+forward+(0,-0.4,0)` com dano, multiplicador de penetração `0.25`, duração `300` e alvo opcional.
4. Sem perseguição, a seta perde gravidade no tick 11; com alvo válido, gira com limite angular progressivo.
5. O acerto direto fora de `chasing`, com dano aceito em entidade viva, aplica/renova `SACRED_SIGN` por `300` ticks (`onHitEntity`, offsets 142–197); acertos de penetração (`chasing` contra alvo diferente de `targetId`) usam `dano*0.25` e não aplicam a marca. A conclusão limpa o cast data.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade marcada com `SACRED_SIGN`/`GUIDING_BOLT` em até `48` blocos |
| Filtro | `isLiveTarget`, `dot>=0.4999999`, `min(distanceToSqr, getId())` |
| Área | sem AOE; seta pontual com perseguição e penetração |
| Dano / tipo de dano | `power/100 * SACRED_ARROW`; penetração `0.25`; tipo de dano da raiz |
| Tempo | cast `20` ticks; efeito `300` ticks; seta `200` ticks |
| Persistência | cast data transitório; `SACRED_SIGN` aplicado/renovado no acerto direto não `chasing` |

## 5. Resultado

- Nicho ocupado: flecha sagrada que exige marca prévia para perseguir e pode aplicá-la/renová-la no acerto direto, com dano de penetração reduzido.
- No pré-cast a raiz não cria a marca: exige `SACRED_SIGN` ou `GUIDING_BOLT` já presente (`lambda$selectTarget$0`, offsets 160–197). A aplicação/renovação ocorre na entidade, em acerto direto não `chasing` com dano aceito (`onHitEntity`, offsets 142–197).
- Sem cura, AOE ou invocação (`N/A` com justificativa: projétil de marcação).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `800 + 150*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * SACRED_ARROW`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Penetração | `0.25` do dano em acerto não primária durante perseguição |
| Marca / duração | pré-requisito no pré-cast; `SACRED_SIGN` por `300` ticks aplicado/renovado no acerto direto não `chasing` |
| Mana | `40 + 10*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `20` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast escolhe alvo já marcado em 48 → seta SPEED=2 → homing até 30 graus → acerto direto não-chasing aplica/renova SACRED_SIGN 300 ticks; acerto de penetração usa 0.25 e não marca`.

## 9. Concepção de nova magia

Assinatura ocupada: flecha sagrada que exige marca prévia para homing, aplica/renova a marca em acerto direto não `chasing` e tem penetração reduzida. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ cadeia da marca reconciliada no bytecode: `lambda$selectTarget$0` exige `SACRED_SIGN`/`GUIDING_BOLT` antes do cast (offsets 160–197) e `SacredArrowEntity.onHitEntity(EntityHitResult)` aplica `SACRED_SIGN` somente fora de `chasing`, após dano aceito em entidade viva (offsets 123–197); não são etapas contraditórias.
- ✅ identidade/hash, `RARE/10/8.0`, `HOLY_RESOURCE`, `LONG`, `800/150/40/10/20`, dano `power/100*SACRED_ARROW`, penetração `0.25`, duração `300`, limiar `dot>=0.4999999`, AABB `inflate(48.0)`, desempate por distância/ID, `SPEED=2.0`, `LIFETIME=200` e `TARGET_HALF_ANGLE_COS=0.5` em `-constants` confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → SacredArrowCastData → SacredArrowEntity → (acerto direto não-chasing) EffectRegistry.SACRED_SIGN`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
