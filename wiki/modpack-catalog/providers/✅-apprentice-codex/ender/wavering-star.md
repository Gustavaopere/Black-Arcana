# Wavering Star

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:wavering_star` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — usa `ShootingStarMantleRuntime`; não declara interface própria |
| Escola | `SchoolRegistry.ENDER_RESOURCE` (Ender) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `1.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=50`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.waveringstar.WaveringStar` |
| Auxiliares da mesma raiz | `ShootingStarMantleRuntime`, `ShootingStarMantleState`, `MantleBlink`, `SoundRegistry.STELLAR_LAUNCH` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("wavering_star", WaveringStar::new)` |
| Config | `LEGENDARY`, nível 1, cooldown `1.0`, `ENDER_RESOURCE`, `CastType.INSTANT`, `setAllowCrafting(false)`, `allowLooting()=false` |
| Coeficientes | `<init>`: `0/0/50/0/0` (poder/por nível/mana/por nível/castTime) |
| Ação | `onCast` chama `ShootingStarMantleRuntime.toggle(player)` somente em `ServerPlayer` |
| Gate | `checkPreCastConditions` usa `ShootingStarMantleRuntime.castError(player)`; erro vira `ui.apprenticecodex.wavering_star.<error>` |
| Manto | exige Curio `back`, sem elytra/Angel Wings/Spectral Wing e contexto de voo válido |
| Alternância | alterna `state.hovering`, cancela elemental/firework/blink e sincroniza |
| Exclusão | blink do manto `DISAPPEAR_TICKS=3`, `APPEAR_TICK=7`, `DURATION=10`, `SPEED=1.5`; bloqueia `QuickBlink` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `wavering_star` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. O pré-cast exige `Player` e `castError(player)==null`; qualquer outro erro é notificado e rejeita o cast.
2. `onCast` executa somente no servidor e chama `ShootingStarMantleRuntime.toggle(player)`.
3. O runtime valida slot `back` do Curios, ausência de elytra/Angel Wings/Spectral Wing e contexto de voo.
4. A alternância muda `state.hovering`, cancela estados elementais/firework/blink conflitantes e sincroniza o novo estado.
5. Como o blink do manto usa a mesma janela, `QuickBlink` e esta raiz são mutuamente exclusivos durante o blink.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | o próprio `ServerPlayer`; nenhum alvo hostil é selecionado |
| Filtro | `castError(player)==null` e contexto de voo válido do manto |
| Área | sem AOE; estado de voo do jogador |
| Dano / tipo de dano | `N/A` — power `0`, sem chave de dano |
| Tempo | cast `0`; blink do manto `10` ticks com desaparecimento no tick 3 e retorno no 7 |
| Persistência | estado em `ShootingStarMantleState`, sincronizado ao cliente |

## 5. Resultado

- Nicho ocupado: alternância instantânea do modo de voo do manto, não um projétil.
- A raiz é apenas gatilho; a autoridade é `ShootingStarMantleRuntime`.
- Sem dano, cura, targeting ou mutação de mundo (`N/A` com justificativa: utility de mobilidade).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `0 + 0*(level-1)` declarado; sem escala ofensiva |
| Dano | `N/A` — nenhuma chave de dano |
| Mana | `50 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Manto | slot `back`; sem elytra/Angel Wings/Spectral Wing; `hovering` alternado |
| Blink | `3`/`7`/`10` ticks e `SPEED=1.5`; exclusão com `QuickBlink` |
| Cooldown | `1.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pré-cast valida castError → toggle no runtime do manto → valida Curios/voo → alterna hovering e cancela blink/firework → sincroniza`.

## 9. Concepção de nova magia

Assinatura ocupada: gatilho de alternância de voo com exclusão de blink. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/1/1.0`, `ENDER_RESOURCE`, `INSTANT`, `0/0/50/0/0`, `setAllowCrafting(false)`, `allowLooting()=false`, `castError` prefixado, `toggle(ServerPlayer)` e exclusão com `QuickBlink` confirmados no artefato 1.0.1.1.
- ⚠️ `physical_qa=NOT_TESTED`: nenhum voo real, equipamento Curios ou alternância em servidor foi executado.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → ShootingStarMantleRuntime → ShootingStarMantleState/MantleBlink`; exclusão mútua com `QuickBlink`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
