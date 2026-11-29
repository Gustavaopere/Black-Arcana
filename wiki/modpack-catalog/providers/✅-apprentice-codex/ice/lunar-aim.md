# Lunar Aim

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:lunar_aim` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — cast data, setas e renderer de mira pertencem à raiz |
| Escola | `SchoolRegistry.ICE_RESOURCE` (Ice) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=60`, `manaCostPerLevel=15`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.lunaraim.LunarAim` |
| Auxiliares da mesma raiz | `LunarAimCastData`, `LunarAimArrowEntity`, `LunarAimArrowRenderer`, `LunarAimTargetRenderEvent`, `EntityRegistry.LUNAR_AIM_ARROW`, `DamageMultiplierKey.LUNAR_AIM` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("lunar_aim", LunarAim::new)` |
| Config | `EPIC`, nível 5, cooldown `8.0`, `ICE_RESOURCE`, `CastType.LONG` |
| Coeficientes | `<init>`: `baseSpellPower=400`, `spellPowerPerLevel=100`, `baseManaCost=60`, `manaCostPerLevel=15`, `castTime=40` |
| Dano | `getSpellPower/100 * damageMultiplier(LUNAR_AIM)` |
| Alvo | `findLookCombatTarget(caster,128.0,1.0)`, com `SyncTargetingDataPacket` e dimensão gravada |
| Salva | `4` projéteis em `directionFromRotation(xRot, yRot-60+40*i)` |
| Entidade | `SPEED=2.0`, `LIFETIME=200`, `STRAIGHT_TICKS=5`, `BURST_TICKS=20` |
| Homing | após tick 5: `maxTurn = 6 + 24*min((tickCount-5)/20,1)` graus, quando `delta>4` e `movement.lengthSqr()>=0.5` |
| Burst | AABB `inflate(2.5)`, dedupe por `getId()`, `20` ticks até descarte |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `lunar_aim` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. O pré-cast trava um alvo em `128` blocos e sincroniza a mira; o `LunarAimCastData` guarda UUID e dimensão.
2. `onCast` cria quatro `LunarAimArrowEntity` com direções defasadas em `40` graus a partir de `yRot-60`.
3. Cada seta permanece reta por `5` ticks; depois passa a girar em direção ao alvo com limite angular progressivo.
4. Colisão com entidade ou bloco ativa burst com raio `2.5` e AABB deduplicada por `getId()`.
5. A conclusão limpa o cast data; o dano da explosão é o mesmo `power/100*LUNAR_AIM` passado a cada seta.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidade travada em `128` blocos; cada seta pode atingir entidades no burst |
| Filtro | `CombatTools.findLookCombatTarget(caster,128.0,1.0)`; burst usa `getId()` para dedupe |
| Área | burst com raio `2.5` em AABB inflada; quatro trajetórias em leque |
| Dano / tipo de dano | `power/100 * LUNAR_AIM`; tipo de dano da raiz |
| Tempo | cast `40` ticks; reto `5` ticks; burst `20` ticks; vida `200` ticks |
| Persistência | cast data transitório; setas em memória |

## 5. Resultado

- Nicho ocupado: salva de quatro setas de gelo com homing tardio e explosão curta.
- O homing não é imediato: começa após 5 ticks e aumenta de `6` para `30` graus em 20 ticks.
- Sem cura, invocação ou área persistente (`N/A` com justificativa: burst transitório por seta).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `400 + 100*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * LUNAR_AIM`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Burst | raio `2.5`; `BURST_TICKS=20`; dedupe por `getId()` |
| Homing | `6 + 24*min((tick-5)/20,1)` graus após tick 5 |
| Mana | `60 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `40` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast trava 128 blocos → 4 setas em leque de 40 graus → retas 5 ticks → homing progressivo → burst 2.5 com dedupe por ID`.

## 9. Concepção de nova magia

Assinatura ocupada: leque homing de gelo com explosão deduplicada. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/5/8.0`, `ICE_RESOURCE`, `LONG`, `400/100/60/15/40`, dano `power/100*LUNAR_AIM`, trava `128/1.0`, quatro direções `yRot-60+40*i`, `SPEED=2.0`, `LIFETIME=200`, `STRAIGHT_TICKS=5`, `BURST_TICKS=20`, homing `6+24*min(...)` e burst `2.5` confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → LunarAimCastData → LunarAimArrowEntity → burst/dedupe → LunarAimTargetRenderEvent`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
