# Quick Blink

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:quick_blink` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — runtime e pacote pertencem à raiz; usa `MantleBlink` como mecanismo de movimento |
| Escola | `SchoolRegistry.ENDER_RESOURCE` (Ender) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=100`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.quickblink.QuickBlink` |
| Auxiliares da mesma raiz | `QuickBlinkRuntime`, `QuickBlinkEvents`, `QuickBlinkClient`, `SyncQuickBlinkPacket`, `ShootingStarMantleRuntime`, `MantleBlink`, `MantleMovement` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("quick_blink", QuickBlink::new)` |
| Config | `EPIC`, nível 3, cooldown `12.0`, `ENDER_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | `<init>`: `0/0/100/0/0` (poder/por nível/mana/por nível/castTime) |
| Recasts | `getRecastCount = 1 + spellLevel`; `getRecastDurationTick()=40` |
| Distância | `getDistance()=5` blocos |
| Gate | exige `ServerPlayer`, `!QuickBlinkRuntime.active(player)` e `!ShootingStarMantleRuntime.state(player).blink.active(gameTime)` |
| Runtime | `begin` calcula direção com `SpellMovementInput.recent` + `MantleMovement.direction(...)` e inicia blink com `distance/4.0` |
| Rede | `Networks.sendToTrackingEntityAndSelf(player, SyncQuickBlinkPacket)`; cliente aplica `accept(..., 1.25)` |
| Conflito | blink do manto: `DISAPPEAR_TICKS=3`, `APPEAR_TICK=7`, `DURATION=10`, `SPEED=1.5` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `quick_blink` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. `checkPreCastConditions` e `onCast` repetem o gate de exclusão contra o próprio runtime e contra o blink do `ShootingStarMantle`.
2. Se ainda não houver recast registrado, `onCast` adiciona `RecastInstance` com `1+level` usos e duração `40` ticks.
3. `QuickBlinkRuntime.begin` lê input recente, normaliza a direção com `MantleMovement.direction(...)` e inicia o blink com `5/4.0`.
4. O servidor sincroniza início, sequência e direção por `SyncQuickBlinkPacket`; o cliente aceita o estado com fator `1.25`.
5. O runtime cancela dano recebido enquanto o blink está ativo e limpa o estado ao final.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | nenhum alvo hostil; deslocamento do próprio `ServerPlayer` |
| Filtro | gate de quiescência dos dois runtimes de blink |
| Área | distância declarada `5` blocos; direção derivada de input frente/lateral e `yRot` |
| Dano / tipo de dano | `N/A` — power `0`, sem chave de dano |
| Tempo | cast `0`; recast de `40` ticks; blink do manto `10` ticks |
| Persistência | estado em mapa por UUID, sincronizado por pacote |

## 5. Resultado

- Nicho ocupado: teleporte curto recastável com exclusão mútua entre feat e manto.
- A direção vem de input recente, não de alvo travado; a raiz não seleciona entidades.
- Sem dano, cura ou mutação de mundo (`N/A` com justificativa: mobilidade instantânea).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `0 + 0*(level-1)` declarado; sem escala ofensiva |
| Dano | `N/A` — nenhuma chave de dano |
| Recasts | `1 + level` usos em `40` ticks |
| Distância / velocidade | `5` blocos; blink interno usa `distance/4.0`, cliente `1.25`, manto `SPEED=1.5` |
| Mana | `100 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`gate de exclusão → RecastInstance 1+level/40 ticks → runtime.begin direção do input → blink 10 ticks → sync packet → limpeza`.

## 9. Concepção de nova magia

Assinatura ocupada: blink instantâneo recastável que bloqueia e é bloqueado pelo manto. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/3/12.0`, `ENDER_RESOURCE`, `INSTANT`, `0/0/100/0/0`, `1+level` recasts, `40` ticks, distância `5`, gates duplos, `distance/4.0`, fator cliente `1.25` e constantes do blink do manto confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → QuickBlinkRuntime → MantleBlink/MantleMovement → SyncQuickBlinkPacket`; exclusão com `ShootingStarMantleRuntime`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
