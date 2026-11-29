# Ars Technica 2.7.6 — Telefeast

Estado: ✅ identidade source/JAR registry; ⚠️ implementação física, config, addons e QA; ⛔ bridge de perk não implementada.

## Identidade e provenance

- **Registry ID:** `ars_technica:glyph_telefeast`. Tipo: **Effect**; Tier source: **II**; mana default: **10**; escola: **Manipulation**.
- **Augments:** Sensitive, Pierce. Valores são defaults do source pin, não custo efetivamente debitado no modpack.
- **JAR instalado:** `ars_technica-1.21.1-2.7.6.jar`, SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`; registro 11/11 comprovado em auditoria binária anterior.
- **Fonte da classe:** [`EffectTelefeast.java`](https://github.com/zeroregard/Ars-Technica/blob/bf34b58ff8908837e5894dee773d3afbd98aa3e3/src/main/java/com/zeroregard/ars_technica/glyphs/EffectTelefeast.java), commit `bf34b58ff8908837e5894dee773d3afbd98aa3e3`. Não há prova de igualdade byte-a-byte do método com o JAR físico. Host de compilação Ars 5.11.0 e Create 6.0.8 diferem dos hosts instalados Ars 5.13.1 / Create 6.0.10.

## Engenharia para perks — caminho causal individual

- **Alvo:** onResolveBlock necessita BlockEntity e lê capability `FluidHandler.BLOCK` primeiro; se presente, segue fluid branch; caso contrário `ItemHandler.BLOCK`. Sensitive habilita uso tentativo de itens não-food/drink; Pierce usa `getBuffCount(Pierce)>0` para encaminhar consumível via `ItemProjectileEntity` em vez de aplicá-lo.
- **Lava:** se tanque contém LAVA e não há forwarding, `handler.drain(250,EXECUTE)` e causa `caster.hurt(lavaDamage,50)`; dano da engine/armadura não é valor de vida final garantido. Esse caminho consome um recurso do tanque antes de tentativa de dano, não deve ser reproduzido pelo RPG.
- **Item/potion:** itera slots, pode extrair unidade, tentar uso via `ConsumptionHelper` e devolver sobrante/recipiente. `PotionFlask` passa por `PotionProviderRegistry` e uso restante; fluid recipes de Create Filling podem drenar líquido. O helper/recipe determina efeitos consumíveis reais; o glyph não transfere comida automaticamente de qualquer fonte.
- **Perks:** não tratar encaminhamento de projétil como nova refeição nem duplicar item, tanque ou efeito. Owner do líquido/inventário é Create/NeoForge e provider.

## Authority, gap e critérios de implementação

- **Authority:** Ars Nouveau mantém a gramática, mana, spell context e casting; Ars Technica mantém processamento auxiliar, itens/fluidos e receita; Create mantém suas recipes e capacidades. RPG Skill Tree só progression/perks/gates via contrato real, não executa a conversão/efeitos.
- **Gap de magia original:** reproduzir uma receita Create com VFX não estabelece identidade de magia Black Arcana. Requer mecanismo original distinto, custos transacionais, proof de targeting, caps/performance, e WorldEffectPolicy para efeitos próprios sobre blocos.
- **Status de hook:** ⛔ sem adapter ou mutabilidade específica provada/testada. ⚠️ Precisa validar jar 2.7.6 contra host 5.13.1, receitas/datapack, reivindicações/protection, FakePlayer, restart, contagem de item/fluido, ciclo das entidades e causalidade exactly-once.

---

## Contrato vigente 2.7.6 (`SHA_EXACT_BINARY_BEHAVIOR`)

1. **Identidade e proveniência:** efeito; ID `ars_technica:glyph_telefeast`; classe `com.zeroregard.ars_technica.glyphs.EffectTelefeast extends AbstractEffect`, construtor `(String,String)`; literais `glyph_telefeast`/`Telefeast` no init estático e `INSTANCE`; registro incondicional em `GlyphRegistry.registerGlyphs()`. Artefato `ars_technica-1.21.1-2.7.6.jar` (3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`). Comandos reproduzíveis: `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `javap -classpath <jar> -p -s -c <classe>`. Todos os valores abaixo vêm do bytecode local SHA-exato; a seção anterior permanece como checkpoint source-pinned (`bf34b58ff8908837e5894dee773d3afbd98aa3e3`, host Ars 5.11.0/Create 6.0.8), sem equivalência byte-a-byte presumida. Offset é do `javap -c` do JAR instalado.
2. **Ativação, causalidade e condições:** `onResolveBlock` exige `BlockEntity` e lê `FluidHandler.BLOCK` primeiro, senão `ItemHandler.BLOCK`; `getBuffCount(AugmentPierce.INSTANCE)` em 39 decide o encaminhamento. `getCompatibleAugments()` 0–9 usa `Set.of(AugmentSensitive.INSTANCE, AugmentPierce.INSTANCE)`. `forwardItem(Level,ItemStack,Vec3,Vec3)` é chamado em 182, 246 e 336.
3. **Efeitos primários e secundários:** ramo de fluido: se o tanque contém `DamageTypes.LAVA` (resource key em offset 28) e não há forwarding, `handler.drain(250,EXECUTE)` (`sipush 250`, offset 52) e `caster.hurt(lavaDamage,50)`; dano final depende de engine/armadura. `forwardItem` cria `ItemProjectileEntity` com offset `-0.5d` (16) via `addFreshEntity` (33), usa `getCraftingRemainingItem` (64/86) e testa `String.contains` em 114–186 para potáveis/comestíveis; `getRecipeManager().getAllRecipesFor` em 1–12 cobre recipes de filling.
4. **Parâmetros e fórmulas exatos:** `defaultTier()` 0–3 = `SpellTier.TWO`; `getDefaultManaCost()` 0–2 = `bipush 10`; `getSchools()` 0–14 = `MANIPULATION`; `getCompatibleAugments()` = `Sensitive`, `Pierce` (via `Set.of`); sem `addDefaultAugmentLimits` nesta classe. `drain(250)` e `hurt(...,50)` são literais de bytecode, não dano de vida garantido nem config medida.
5. **Grafo técnico e consumidores:** `GlyphRegistry.registerGlyphs()` → `EffectTelefeast.onResolveBlock` → (`FluidHandler.BLOCK` → `drain(250)`/`hurt` | `ItemHandler.BLOCK` → `ConsumptionHelper`/`PotionProviderRegistry` → `forwardItem` → `ItemProjectileEntity.addFreshEntity`). Nenhum consumidor Black Arcana é criado; capacidades são NeoForge/Create.
6. **Autoria, estado e persistência:** autor zeroregard; `INSTANCE` sem NBT próprio. `N/A` para sync/reload, com justificativa: consumo e encaminhamento são transações sobre capacidades do nível no servidor.
7. **Interoperabilidade e design de perks:** observáveis são `getBuffCount(Pierce)`, `drain(250)`, `DamageTypes.LAVA`, `hurt(...,50)`, `getCraftingRemainingItem` e `ItemProjectileEntity`. Um perk não deve tratar projétil como nova refeição nem duplicar item/tanque/efeito. `NO_MUTATION`/fail-closed.
8. **Validação e pendências:** `javap -classpath $jar -p -s -c com.zeroregard.ars_technica.glyphs.EffectTelefeast` e dossiê `../EXACT-BINARY-GLYPHS-2.7.6.md`. Corpo de `forwardItem`/`ConsumptionHelper`, recipes de filling, dano efetivo, claims e QA física: `NÃO VERIFICADO`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
