# Reach — perk `ars_additions:thread_reach`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Registry ID: `ars_additions:thread_reach`; nome exibido `Reach`
- Classe: `com.github.jarva.arsadditions.common.perk.ReachPerk`, singleton `INSTANCE`, subtipo de `com.hollingsworth.arsnouveau.api.perk.Perk`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

O construtor chama `ArsAdditions.prefix("thread_reach")` e passa o `ResourceLocation` ao construtor de `Perk` (`ReachPerk` offsets 6-13). `getLangName()` retorna `Reach` (offsets 15-20). A descrição própria é "Increases entity and block interaction distances by 1 for each level." (offsets 21-26). Há uma raiz semântica (`thread_reach`); os dois modificadores são atributos derivados da mesma raiz e não contam como duas identidades. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3, dump `javap-...common.perk.ReachPerk.txt` com `javap -classpath "$JAR" -p -s -c`.

## 2. Ativação, causalidade e condições

`applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int slotValue, EquipmentSlotGroup)` é o ponto de entrada observado (`ReachPerk` offsets 27-53). O `int` recebido é o valor do slot de Thread fornecido pelo Ars Nouveau; o bytecode não aplica limite, piso ou condição própria antes de converter `iload_3` com `i2d`. Não há evento, tick ou gatilho de scalpel além da chamada do sistema de perk; o chamador permanece `NÃO VERIFICADO` neste JAR.

## 3. Efeitos primários e secundários

Dois `AttributeModifier` são adicionados ao componente de atributos do item, ambos com `Operation.ADD_VALUE` e ambos usando `INSTANCE.getRegistryName()` como ID:

- `Attributes.BLOCK_INTERACTION_RANGE` (offsets 30-41);
- `Attributes.ENTITY_INTERACTION_RANGE` (offsets 42-52).

O valor de cada modificador é `slotValue` convertido a `double`. Não há efeito de dano, movimento, alcance de spell ou modificador terceiro no bytecode. Aplicação final no servidor depende do motor de atributos vanilla e da efetiva atribuição do slot pelo Ars Nouveau: `runtime_dispatch=NOT_VERIFIED`.

## 4. Parâmetros e fórmulas exatas

`delta = +slotValue` por nível; descrição declara `+1` por nível. Operação `ADD_VALUE` em ambos os atributos; o `EquipmentSlotGroup` é passado diretamente para `withModifierAdded`. N/A para área, duração e XP: o contrato é um modificador estático de atributo. `PERK-READY` aqui cobre apenas a fórmula observada, não ao stacking em runtime.

## 5. Grafo técnico e consumidores

`ReachPerk.applyAttributeModifiers` → `ItemAttributeModifiers.withModifierAdded` → `Attributes.BLOCK_INTERACTION_RANGE` / `ENTITY_INTERACTION_RANGE`. O chamador do sistema de perk do Ars Nouveau não está no JAR auditado (`NÃO VERIFICADO`). Consumo por RPG Skill Tree ou Black Arcana não existe neste artefato; qualquer ponte futura seria uma segunda concessão e não é homologada.

## 6. Autoria, estado e persistência

Owner é o thread de armadura do Ars Nouveau; alvo é o portador do item. Estado: componente `ItemAttributeModifiers` do `ItemStack`; não há arquivo, cooldown ou contador próprio. Projeto/mudança de mundo: N/A. `perk_certification=NOT_CERTIFIED` no sentido de homologação de runtime; o certificado documental cobre somente o contrato estático.

## 7. Interoperabilidade e design de perks

Pontos observáveis: ID `thread_reach`, dois atributos vanilla, operação `ADD_VALUE`, valor igual ao slotValue. Um perk de terceiros não deve re-adicionar alcance ao equipar o Thread nem converter o modificador em attribute grant separado. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `iload_3`/`i2d` em ambos os construtores (offsets 36-37 e 47-48), `ADD_VALUE` nos offsets 38 e 49 e os dois `withModifierAdded` (offsets 41 e 52). `slotValue` efetivo, stacking de múltiplas fontes e aceitação pelo motor de atributos: `NÃO VERIFICADOS`. `provider_universe_closed=false`; este é o único objeto `perks/` da fatia observada.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -classpath "$JAR" -p -s -c com.github.jarva.arsadditions.common.perk.ReachPerk` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:thread_reach`, nome `Reach`, classe `ReachPerk` no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3; dump `ReachPerk` |
| Comportamento | Dois `withModifierAdded` com `ADD_VALUE` e valor `slotValue`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | `+slotValue` por nível; sem clamping no bytecode; descrição declara `+1`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Portador do item; N/A para área/duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: modificador de atributo, sem custo Source ou XP. | Esta ficha, seção 4 |
| Integração e autoridade | Provider-owned; chamador externo `NÃO VERIFICADO`; nenhum hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode SHA-exato; runtime/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
