# `dark_horn` — consumível e moeda — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `net.raptorzizi.acolyte.item.consumables.DarkHornItem`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado; nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

- Registry exato: `acolyte:dark_horn`; classe `net.raptorzizi.acolyte.item.consumables.DarkHornItem`, superclass `net.minecraft.world.item.Item`. Não registra nova magia, poção ou identidade de perk (`+0` spells standalone sob Acolyte).
- Tradução `item.acolyte.dark_horn` em `assets/acolyte/lang/en_us.json`; a descrição funcional aqui é interpretação técnica própria.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModItemsRegistry.<clinit>()V` | PC 24–37: `String dark_horn`, `DeferredRegister$Items.register` e `InvokeDynamic #1` |
| S2 | `ModItemsRegistry.lambda$static$1();` | PC 0–20: `new DarkHornItem`, `Item$Properties.food(ModFoodProperties.DARK_HORN)` |
| S3 | `ModFoodProperties.<clinit>()V` | PC 24–49: nutrition `6`, saturationModifier `0`, `alwaysEdible` |
| S4 | `DarkHornItem.getUseAnimation`/`getUseDuration` | PC 0–3 / 0–2: `UseAnim.EAT`, `bipush 24` |
| S5 | `DarkHornItem.use(Level,Player,InteractionHand)` | PC 0–13: `Player.startUsingItem`, `InteractionResultHolder.consume` da stack da mão |
| S6 | DarkHornItem.finishUsingItem | PC 0–104: guarda `!Level.isClientSide`, `INSTANT_MANA` amplificador 3 e `BAD_OMEN` 6000/4, delega a `Item.finishUsingItem` |
| S7 | `ModPotionRegistry.addRecipes(RegisterBrewingRecipesEvent)` | PC 22–113: Awkward+POTION → OMINOUS_BOTTLE amplificador 4 |

## 2. Ativação, causalidade e condições

`use` chama `Player.startUsingItem(hand)` e devolve `InteractionResultHolder.consume(getItemInHand(hand))` (PC 0–13). A animação é `UseAnim.EAT` e a duração é **24 ticks** (1,2 s a 20 TPS). Alvo: o próprio consumidor (`LivingEntity` recebido em `finishUsingItem`); não há aquisição de alvo externo, projétil, raio, owner local ou verificação de.permission nesta classe.

Os efeitos customizados só são aplicados quando `Level.isClientSide=false` (PC 0–4 do `finishUsingItem`; no cliente a classe vai direto à delegação final). `MobEffectRegistry.INSTANT_MANA` com `(Holder, duração=0, amplificador=3)` (PC 7–19) e, em seguida, `MobEffects.BAD_OMEN` com `(Holder, 6000, 4, false, true, true)` (PC 75–96). Para efeito instantâneo, o consumidor é origem direta, origem indireta e alvo, com fator `dconst_1` (1); caso contrário a classe chama `LivingEntity.addEffect`.

A devolução/consumo da stack e a parte alimentar são de `Item.finishUsingItem` (PC 97–104). Não há `shrink` local, cooldown explícito, custo de mana ou escrita de dado persistente nestes métodos.

## 3. Efeitos primários e secundários

`MobEffectRegistry.INSTANT_MANA` com `(Holder, duração=0, amplificador=3)` (PC 7–19) e, em seguida, `MobEffects.BAD_OMEN` com `(Holder, 6000, 4, false, true, true)` (PC 75–96). A quantidade de mana restaurada pelo `INSTANT_MANA` pertence ao Iron's e não é convertida em valor fixo por Acolyte. `applyInstantenousEffect`/`addEffect` são uma **tentativa** de aplicação no servidor lógico; aceitação, imunidade e resultado final pertencem ao host e permanecem `physical_qa=NOT_TESTED`.

Não há dano, cura direta, status de movimento, projétil, AOE, teleporte, summon ou alteração de bloco nesta classe. O `BAD_OMEN` de `dark-horn` é um efeito vanilla aplicado ao próprio consumidor; `demon-horn` não aplica `BAD_OMEN`.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Comida | nutrition `6`, saturationModifier `0`, `alwaysEdible` (`ModFoodProperties.<clinit>`) |
| Animação / duração de uso | `UseAnim.EAT`, `24` ticks (constante `bipush 24`) |
| Lado | efeitos somente se `Level.isClientSide == false` |
| Efeito mana | `INSTANT_MANA` amplificador 3 e `BAD_OMEN` 6000/4 |
| Fator instantâneo | `dconst_1` (1) com consumidor como source/target |
| Efeito adicional | `BAD_OMEN`: duração 6000 ticks (300 s a 20 TPS), amplificador 4 (nível V), ambient=false, particles=true, icon=true |
| Brewing | `Items.POTION` com `POTION_CONTENTS=Potions.AWKWARD` + `DARK_HORN` → `Items.OMINOUS_BOTTLE` com `OMINOUS_BOTTLE_AMPLIFIER=4`; `DataComponentIngredient.of(false, awkwardStack)` |

`ModPotionRegistry.addRecipes` tem `@SubscribeEvent` e a classe `@EventBusSubscriber(modid="acolyte")` no binário: é consumidor **ativo**, não holder sem uso. Nenhuma poção ou magia nova é registrada por Acolyte nesse caminho. Não presumir comportamento de componentes extras sem testar a versão NeoForge instalada.

## 5. Grafo técnico e consumidores

Cadeia: `ModItemsRegistry.<clinit>` → `lambda$static$1` → `DarkHornItem` → `use`/`finishUsingItem` → efeitos do host → `Item.finishUsingItem` (consumo/alimentação). Consumidores do item no dump SHA-exato: `ModPotionRegistry`, `AdditionalWanderingHornTrades` (ofertas de comércio) e `ModCreativeModeTabs`; loot tables declarativas: `data/acolyte/loot_table/entities/lieutenant.json`. Loot é entrada de pool, não garantia de drop. A ficha [Horn Merchant](../entities/horn-merchant.md) documenta o comerciante. Não há consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém o item, a comida, o gatilho de uso e a escolha de efeitos; Iron's detém `INSTANT_MANA`/`INSTANT_MANA_TWO` e sua fórmula; Minecraft/NeoForge detêm `BAD_OMEN`, brewing, efeitos e liquidação de stack. owner/caster/target é o próprio `LivingEntity` que completa o uso. Sem NBT, packet, serializer, sincronização própria, owner externo ou divergência save/memória nestes métodos. A aplicação em servidor lógico não demonstra replicação visual em clientes.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Consumível e moeda; brewing aponta para poção do host, sem nova identidade Acolyte. Não criar identify duplicada. |
| Targeting / proteção | Alvo é o próprio consumidor; sem alvo externo, raio ou veto nesta classe. Imunidade pertence ao host. |
| Dano / cura / atributos | Sem dano; `INSTANT_MANA` amplificador 3 e `BAD_OMEN` 6000/4. Não criar multiplicador ou segundo proc ao observar o efeito. |
| Custos / casting / mana | Uma stack consumida por `Item.finishUsingItem`; sem mana/XP local; brewing consome a entrada 1:1. |
| Delay / cooldown / recast | Duração de uso de 24 ticks; sem cooldown explícito nestes métodos. Cooldown do host não foi alterado. |
| Movimento / animação | `UseAnim.EAT`; sem movimento próprio. Compatibilidade Epic Fight **NÃO TESTADA**. |
| Persistência / multiplayer | Sem NBT/packet próprios; aplicação apenas no lado lógico. Sincronização/relog **NÃO TESTADOS**. |
| Eventos / Mastery / exatamente uma liquidação | Um `finishUsingItem` por uso concluído; sem evento de conclusão local. Não premiar Mastery por usar. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S7 e as checagens do [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3. A segunda leitura crítica confirmou o guarda `isClientSide`, o construtor de `MobEffectInstance`, o ramo `isInstantenous`, o fator `dconst_1` e os parâmetros de `BAD_OMEN`/brewing. Nenhum hook mutador foi homologado.

`NOT_TESTED`: conferir o hash instalado, uso em servidor dedicado, criativo/sobrevivência, multiplayer, efeito real do `INSTANT_MANA` no Iron's instalado, imunidade/aceitação de efeitos, brewing na versão NeoForge do pack e uma única liquidação de stack por uso.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe, food properties e consumidores no dump SHA-exato. | §1; [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | `use`, animação, duração, guarda de lado e efeitos lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | nutrition 6, 24 ticks, amplificador/fator e brewing. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Consumidor como alvo; sem área; uso de 24 ticks; duração de `BAD_OMEN` 6000 quando aplicável. | Esta ficha, §§2–4 |
| Custos e aprendizagem | Uma stack por uso; sem mana/XP/perk local; brewing 1:1. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (item/efeito) → Iron's (`INSTANT_MANA`) → vanilla (efeitos/consumo). | Esta ficha, §§5–7 |
| Grau de validação | Bytecode SHA-exato; efeito real, brewing e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ITEMS-BYTECODE-CONTRACTS.md) §3–4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
