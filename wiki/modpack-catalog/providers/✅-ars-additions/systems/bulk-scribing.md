# Bulk Scribing — `ars_additions:bulk_scribing`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.common.recipe.imbuement.BulkScribingRecipe` (+ `Serializer`)
- Suporte: Ars Nouveau `IScribeable`, `ItemCasterProvider`, `ANFakePlayer`, Imbuement Chamber
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:bulk_scribing` é um tipo de recipe customizado, não um item. O ZIP contém **uma** instância genérica: `recipe/bulk_scribing/bulk_scriber.json` = `{"type":"ars_additions:bulk_scribing","id":"ars_additions:bulk_scriber"}` — sem saída fixa; `BulkScribingRecipe` opera sobre itens compatíveis. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3; dumps `javap-com.github.jarva.arsadditions.common.recipe.imbuement.BulkScribingRecipe.txt` e `...$Serializer.txt`.

## 2. Ativação, causalidade e condições

- `matches`: o reagent do Imbuement Chamber é o item **destino** a sibilar; exige exatamente **um** pedestal que atue como source/scriber.
- `findScriber`/`isScriber`: aceita Ars Spell Book, Ars Spell Parchment e Ars Manipulation Essence; o pedestal deve expor spell não vazio via contrato de caster do provedor.
- Destino elegível se implementa Ars `IScribeable`, **ou** `ItemCasterProvider` com spell diferente do source. Blank Parchment é convertido em Spell Parchment antes de sibilar.
- Um estado sem caster válido é rejeitado por `matches` antes de `assemble`; o fallback de custo não chega a ser cobrado no caminho normal.

## 3. Efeitos primários e secundários

Efeito observável: transferência da configuração/spell do scriber para o item destino, mantendo o tipo do destino. `assemble` copia o stack de destino e chama `IScribeable.onScribe` usando `ANFakePlayer` com o pedestal scriber na mão principal — a transferência é delegada ao próprio item, sem cópia manual de NBT arbitrário. Não há mana, XP, dano, teleporte nem alteração de inventário além da própria configuração; a aceitação em jogo do `onScribe` não é afirmada.

## 4. Parâmetros e fórmulas exatas

- Custo normal: exatamente o **spell cost** armazenado no pedestal scriber (via contrato de caster do provedor).
- Fallback: **1000 Source** no método `getSourceCost` quando nenhum caster válido é encontrado — estado que `matches` rejeita antes de craftar (portanto não é custo normal).
- Pedestais: **1** obrigatório; reagent: 1 item de destino.
- Receita: `ars_additions:bulk_scriber`, `type = ars_additions:bulk_scribing`, sem `result` fixo no JSON.
- N/A para AOE, duração, tier, XP e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`Imbuement Chamber` → `BulkScribingRecipe.matches` (reagent + 1 pedestal + scriber válido + destino elegível) → `getSourceCost` (spell cost; fallback 1000) → `assemble` → `ANFakePlayer` → `IScribeable.onScribe(destino)`. A cadeia para no `onScribe` do item de destino; o conteúdo específico transferido pertence à implementação do provedor e não foi perseguido. `Serializer` apenas decodifica `id`/`type`.

## 6. Autoria, estado e persistência

Owner é o jogador que opera o Imbuement Chamber; estado é o spell/configuração já existente nos stacks de scriber/destino. Não há ledger paralelo, cooldown, contador próprio nem SavedData. A fonte de autoridade é o item scriber e o contrato `IScribeable` do destino; nenhum hook de terceiros é homologado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: tipo de recipe, a instância `bulk_scriber`, o pedestal único, o custo igual ao spell cost, o fallback 1000 (estado inválido) e o `onScribe` delegado. Um perk não deve copiar spell NBT por conta própria, inferir um novo cast da operação de scribing, cobrar segunda transação de recurso ou traduzir spell Ars em persistência Black Arcana sem contrato explícito. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `matches` com pedestal único e classes aceitas; `getSourceCost` com spell cost normal e fallback `1000`; `assemble` com `stack.copy()` + `ANFakePlayer` + `onScribe`. Receita lida do ZIP com SHA-1 `ce2440b6`. Não verificados: aceitação em jogo do `onScribe`, teor exato dos spells transferidos, config efetiva e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only do JSON. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:bulk_scribing` com instância `bulk_scriber` no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3; dump `BulkScribingRecipe` |
| Comportamento | `matches` + `assemble` delegando a `IScribeable.onScribe` via `ANFakePlayer`. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | 1 pedestal; custo = spell cost; fallback 1000 em estado inválido. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Item destino scribable; N/A para AOE, raio e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo é spell cost; sem XP, Mastery ou custo de uso. | Esta ficha, seção 4 |
| Integração e autoridade | Dono da transferência é `IScribeable`; sem ledger paralelo nem hook. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
