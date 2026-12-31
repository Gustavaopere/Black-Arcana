# Iron's Table Binding and Extraction

## Evidence boundary

Artefato alvo: `ars_n_spells-3.4.5.jar` (SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`, 3.885.178 bytes). Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md) e [evidence-universe-closure-3.4.5.md](../evidence-universe-closure-3.4.5.md).

## Contrato técnico estático — 3.4.5

Escopo: `claim_scope="STATIC_TECHNICAL_CATALOG_ONLY"` (sem mutação/runtime).

1. **Identidade e proveniência:** raiz semântica `com.otectus.arsnspells.spell.irons.IronsTableBindHandler` + `com.otectus.arsnspells.spell.irons.IronsTableExtraction` + `com.otectus.arsnspells.spell.irons.IronsInscriptionPolicy` + `com.otectus.arsnspells.spell.irons.IronsProxySlotWriter`, com mixins `com.otectus.arsnspells.mixin.irons.MixinInscriptionTableMenu`, `MixinInscriptionResultSlot`, `MixinInscriptionTableScreen`. Provider/modId `ars_n_spells` 3.4.5, NeoForge 1.21.1/Java 21, JAR SHA-exato.

2. **Ativação, causalidade e condições:** `MixinInscriptionTableMenu` intercepta `handleButtonClick` (offset 0–94): só `ServerPlayer` em menu Iron's com `spellBookSlot` não vazio e `scrollSlot` não vazio; avalia `IronsInscriptionPolicy.evaluate(scroll)` (`ANS_CARRIER`, `ANS_BLANK`, `INVALID_ANS`, `NATIVE_SCROLL`, `OTHER`). Para scroll ANS carrier válido, cancela ação vanilla e chama `IronsTableBindHandler.handle(...)`; para `ANS_BLANK/INVALID_ANS` cancela e notifica recusa. `MixinInscriptionTableMenu` também intercepta `setupResultSlots` (0–169) para pré-visualizar extração de entrada ANS quando há slot selecionado e spellbook sem scroll; `MixinInscriptionResultSlot.mayPickup` (0–76) e `remove/onTake` (0–87) validam/comitam extração. `MixinInscriptionTableScreen` (client, 0–49) bloqueia clique de inscrever quando o verdict local é ANS/blank/invalid.

3. **Efeitos primários e secundários:** bind bem-sucedido: `IronsSpellbookBinder.bind(spellBook, carrierScroll, player, CONTEXT, Caller.TABLE)`; posta `InscribeSpellEvent` (cancelável, 0–55 em handler), consome 1 item do scroll, marca `slotsChanged(scrollSlot)` e concede advancement `ars_n_spells:bind_spell`. Extração: `preview` cria scroll carrier/proxy correspondente (ou resultado de remoção) e `commit` aplica somente se `fresh(preview,currentBook)`; falhas retornam `ItemStack.EMPTY` e podem remover slot proxy órfão/não carregado de forma fail-closed.

4. **Parâmetros e fórmulas exatos:** `IronsInscriptionPolicy.evaluate` aceita carrier ANS quando `ScrollKind.classify==ANS_CARRIER`, `CrossModSpellComponents.schemaVersion <= 1`, payload dentro de budget, não-blank, glyph IDs completos (`ArsSpellIntegrity.missingGlyphIds` vazio) e não-blacklisted (`cross_cast_blacklist`). `IronsTableExtraction.preview` (0–285) recusa com `reasonKey`/`chatColor`: `locked`, `newer_format` (`schemaVersion>1`), `orphan` (slot nativo carregado mas proxy pool não encontrado), `duplicate` (já inscrito), `unavailable` (spell Iron's não disponível), `unreadable`/payload inválido. `commit` (0–210) restaura capacidade nativa com `NATIVE_BASE_CAPACITY` quando lista fica vazia e limpa componentes ANS; ao remover proxy usa `CrossModSpellComponents.withoutProxyPoolId`/`removeEntryByProxyPoolId`.

5. **Grafo técnico e consumidores:** consumidores host: `InscriptionTableMenu`, `InscriptionTableScreen`, `ResultSlot` (Iron's). Dependências internas: `IronsSpellbookBinder` (bind real e limites), `ScrollKind`/`IronsBookBindingUtil`/`ArsSpellIntegrity`/`ArsSpellExportUtil`, `CrossModSpellComponents`/`CrossModSpellList`, `IronsProxySlotWriter` (expansão de slot proxy e `NATIVE_BASE_CAPACITY`), `ArsCrossProxyRegistry`, `AdvancementUtil`. `ArsCrossProxyHiding` é separado (hiding/UX de proxy), não dono desta inscrição de tabela.

6. **Autoria, estado e persistência:** autoria é o `ServerPlayer` que opera a mesa. Estado mutado fica no `ItemStack` do spellbook/scroll (componentes ANS, schema version, lista de spells nativa/proxy) sob controle do menu; sem attachment de mundo. Eventos `InscribeSpellEvent` podem cancelar bind.

7. **Interoperabilidade e design de perks:** boundary observável: verdict de policy, preview/commit de extração, `IronsSpellbookBinder` caller `TABLE`, e IDs de recusa. Perks futuras não devem burlar validação de integridade/schema/blacklist/capacidade; qualquer mutação fora do fluxo de menu deve ser `NO_MUTATION` por default.

8. **Validação e pendências:** evidência estática por `javap`/Vineflower de handlers, policy, extraction e mixins citados; recipes/advancement de binder/loom são infraestrutura relacionada mas a inscrição de mesa é comprovada por código. Config efetiva da instalação local: `NÃO VERIFICADO`. QA físico/runtime: `NOT_TESTED`. Hook mutador: `NOT_VERIFIED`.
