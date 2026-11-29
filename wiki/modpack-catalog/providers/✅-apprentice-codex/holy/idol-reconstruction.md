# Idol Reconstruction

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:idol_reconstruction` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — depende de `UndyingEmblemRuntime`; não declara interface própria |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `10.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=10`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.idolreconstruction.IdolReconstruction` |
| Auxiliares da mesma raiz | `UndyingEmblemRuntime`, `UndyingEmblemClientState`, `UndyingEmblemConfigState`, `ItemRegistry.UNDYING_EMBLEM` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("idol_reconstruction", IdolReconstruction::new)` |
| Config | `EPIC`, nível 1, cooldown `10.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS`, `setAllowCrafting(false)`, `allowLooting()=false` |
| Coeficientes | `<init>`: `0/0/10/0/24000` (poder/por nível/mana/por nível/castTime) |
| Cast efetivo | `remaining<=0 → 10`; senão `ceil(remaining/multiplier)` arredondado para cima em blocos de `10`, limitado a `[10, getCastTime]` |
| Multiplicador | servidor: `ApprenticeCodexServerConfig.undyingEmblemReconstructionSpeedMultiplier()`; cliente: `UndyingEmblemConfigState.reconstructionSpeedMultiplier()` |
| Gate | exige `Player`, emblema equipado e cooldown ativo; falhas `not_found_emblem` / `no_cool_down` |
| Avanço | `onCast` chama `advanceCooldown(player, 10*max(0, multiplier-1))`; invalidate chama `cancelReconstructionCast(player)` |
| Emblema | `COOLDOWN_TICKS=24000`, `CAST_INTERVAL_TICKS=10`, slot `apprenticecodex_undying_emblem`; ao zerar, cancela cast ativo com `Utils.serverSideCancelCast(player, false)` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `idol_reconstruction` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. O pré-cast verifica emblema equipado e cooldown pendente; sem um dos dois, envia action bar e retorna `false`.
2. `getEffectiveCastTime` usa o cooldown restante, o multiplicador de aceleração e arredondamento em blocos de 10 ticks.
3. Durante o cast contínuo, `onCast` valida novamente as condições e avança o cooldown em `10*max(0,multiplier-1)` ticks.
4. Se as condições deixarem de valer, `UndyingEmblemRuntime.cancelReconstructionCast(player)` interrompe o cast.
5. Quando o cooldown do emblema zera, o runtime cancela o cast ativo desta raiz; a raiz não aplica dano.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | o próprio portador do `UNDYING_EMBLEM`; nenhum alvo hostil é selecionado |
| Filtro | `UndyingEmblemRuntime.isEquipped(player)` e `isOnCooldown(player)` no servidor |
| Área | sem AOE; efeito é aceleração de reconstrução do emblema |
| Dano / tipo de dano | `N/A` — power `0` e nenhum `DamageMultiplierKey` nesta raiz |
| Tempo | `castTime=24000` declarado; efetivo calculado pelo cooldown restante e multiplicador |
| Persistência | estado em `UNDYING_EMBLEM_STATE`, não nesta raiz |

## 5. Resultado

- Nicho ocupado: reconstrução acelerada do emblema durante o cooldown, sem dano ou cura direta.
- A duração não é constante: depende de cooldown restante e multiplicador, com piso `10` e teto `24000`.
- Sem targeting ofensivo, AOE, invocação ou mutação de mundo (`N/A` com justificativa: utility ligada a Curio).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `0 + 0*(level-1)` declarado; sem escala ofensiva |
| Dano | `N/A` — nenhum multiplicador de dano consumido |
| Reconstrução | avanço `10*max(0,multiplier-1)` ticks por `onCast` |
| Cast efetivo | `clamp(ceil10(ceil(remaining/multiplier)), 10, 24000)`; `remaining<=0 → 10` |
| Mana | `10 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `10.0` s declarado; efetivo **NÃO VERIFICADO** |
| Config do emblema | multiplicador e cooldown efetivos permanecem **NÃO VERIFICADOS** |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`gate emblema+cooldown → cast contínuo com duração derivada do restante → avança cooldown em blocos de 10 → runtime cancela ao zerar`.

## 9. Concepção de nova magia

Assinatura ocupada: canalização de reconstrução atrelada a cooldown de Curio, com duração derivada. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/1/10.0`, `HOLY_RESOURCE`, `CONTINUOUS`, `0/0/10/0/24000`, `setAllowCrafting(false)`, `allowLooting()=false`, fórmula de `getEffectiveCastTime`, gates de emblema/cooldown, avanço `10*max(0,multiplier-1)` e constante `24000` do emblema confirmados no artefato 1.0.1.1.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → UndyingEmblemRuntime/ClientState/ConfigState → `UNDYING_EMBLEM_STATE` → cancelamento do cast`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
