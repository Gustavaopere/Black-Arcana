# Soul Conversion

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:soul_conversion` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `HiddenFromEldritchResearch`; `requiresLearning()=false`, `allowLooting()=false` |
| Escola | `SchoolRegistry.ELDRITCH_RESOURCE` (Eldritch) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `30.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=500`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.soulconversion.SoulConversion` |
| Auxiliares da mesma raiz | `MalumStaffChargeBridge`, `ManaSoulTransducerEvents`, `HiddenFromEldritchResearch`, `DamageMultiplierKey` **não consumido** |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("soul_conversion", SoulConversion::new)` |
| Config | `LEGENDARY`, nível 1, cooldown `30.0`, `ELDRITCH_RESOURCE`, `CastType.LONG`, `setAllowCrafting(false)` |
| Coeficientes | `<init>`: `0/0/500/0/30`; `config.enabled = MalumStaffChargeBridge.isAvailable()` |
| Disponibilidade | `isEnabled()` exige `ModList.get().isLoaded("malum")` e `super.isEnabled()` |
| Ordem de falha | `not_installed_malum` → `not_found_transducer` → `already_fully_charged` → `disabled` |
| Recuperação | `recoverFully(player)` grava `StaffAbilityData(0, 0.0F)` e chama `syncData` |
| Dívida | `needsRecovery(entity)` exige `STAFF_ABILITIES` com `getStaffChargeDebt() > 0` |
| Cancelamento | `onServerCastTick` chama `Utils.serverSideCancelCast(player, false)` se qualquer falha aparecer |
| Transdutor | `apprenticecodex:mana_soul_transducer_duration` (`ADD_MULTIPLIED_TOTAL`) e `..._recovery` (`ADD_MULTIPLIED_BASE`) |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/ac10_evidence/javap1011_ac10.txt` (53 classes, 1.219.665 bytes, EXIT=0, SHA-256 `AD16D420D22C80425B69204A2A27273F12BC26E682AB67091B9AE8403944D9F6`) e `scratch/ac10_evidence/javap1011_ac10_aux.txt` (144.421 bytes, EXIT=0, SHA-256 `76FC059F3B5EA0431B2E8CAD7DE16AAA56E390455C739626247E5DB29E590A7E`); segunda passa com `-constants` em `scratch/ac10_evidence/javap1011_ac10_second_pass.txt` (333.041 bytes, EXIT=0, SHA-256 `54E85BA9701F5B30C24F2440AF945BD456EA2825444F7CEF67CBBDFE67972735`). Decompilação de apoio: Vineflower 1.12.0: `scratch/ac10_sources.txt` (44 fontes, 322.229 bytes, SHA-256 `9F291084D4EC6234302E594B8CC7B03D600DAF0444F3BE11C2BD48A36B4514C4`), com fontes individuais em `scratch/vf_apprentice1011_ac10`. Em divergência, o bytecode prevalece. O ID textual `soul_conversion` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`.

## 3. Casting / execução

1. O construtor habilita a raiz somente se a ponte detecta Malum carregado; `isEnabled()` repete a verificação.
2. `checkPreCastConditions` chama `failureKey` na ordem fixa e envia action bar com a chave de falha correspondente.
3. `ManaSoulTransducerEvents.isEquipped(entity)` exige o transdutor; `needsRecovery` exige dívida de carga positiva.
4. `castSpell` e `onCast` repetem o gate; somente `onCast` com `failureKey()==null` chama `MalumStaffChargeBridge.recoverFully(player)`.
5. Se uma falha surgir durante o cast, `onServerCastTick` cancela o cast sem cobrar efeito adicional.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | o próprio `ServerPlayer`; nenhum alvo hostil é selecionado |
| Filtro | Malum instalado, transdutor equipado e dívida de carga positiva |
| Área | sem AOE; efeito é recarga total da staff do Malum |
| Dano / tipo de dano | `N/A` — power `0` e nenhuma chave `DamageMultiplierKey` consumida |
| Tempo | cast `30` ticks; sincronização de `StaffAbilityData` imediata |
| Persistência | estado de carga pertence ao Malum, não a esta raiz |

## 5. Resultado

- Nicho ocupado: conversão de mana em recarga completa de staff do Malum, condicionada a mod opcional.
- A raiz não cria dano, cura ou criatura; o efeito é escrita de estado via ponte de compatibilidade.
- Sem hook mutador homologado: a ponte é observada, não adaptada para Black Arcana (`NO_MUTATION`).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `0 + 0*(level-1)` declarado; sem escala ofensiva |
| Dano | `N/A` — nenhum multiplicador consumido |
| Mana | `500 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Carga | `recoverFully` grava `(0, 0.0F)` e sincroniza; `needsRecovery` exige `debt > 0` |
| Modificadores | duration `ADD_MULTIPLIED_TOTAL`, recovery `ADD_MULTIPLIED_BASE` no transdutor |
| Cooldown | `30.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `30` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower`, nível e aos multiplicadores declarados pelo host; valores efetivos dependem de config/atributos não verificados.
- **B — callback verificado:** os call sites listados pertencem à raiz/auxiliares observados; não são hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem, geometria ou estado de movimento exigiria substituir raiz/entidade/runtime com risco de duplicar disparos, cura ou transição. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`gate Malum/transdutor/dívida → cast LONG → recalc de falha a cada tick → recoverFully grava StaffAbilityData(0,0) e sincroniza`.

## 9. Concepção de nova magia

Assinatura ocupada: utility de recarga de staff condicionada a Malum, escondida da pesquisa de Eldritch. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/1/30.0`, `ELDRITCH_RESOURCE`, `LONG`, `0/0/500/0/30`, `setAllowCrafting(false)`, `HiddenFromEldritchResearch`, `requiresLearning()=false`, ordem de quatro falhas, `ModList.isLoaded("malum")`, `recoverFully(0,0.0F)` e `needsRecovery(debt>0)` confirmados no artefato 1.0.1.1.
- ⚠️ Malum e o transdutor não foram executados; disponibilidade efetiva e sincronização em runtime permanecem `NÃO VERIFICADOS`.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ este lote cobre as dez raízes restantes do recorte observado; o universo integral do provider permanece `NÃO VERIFICADO` e `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

`raiz → MalumStaffChargeBridge → StaffAbilityData/STAFF_ABILITIES → ManaSoulTransducerEvents`.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
