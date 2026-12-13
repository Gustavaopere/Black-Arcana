# Enchanted Circlet

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Converte encantamentos de atributo em bônus do portador e reduz o ataque físico.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `ENCHANTED_CIRCLET` → `apprenticecodex:enchanted_circlet`. Encaixe declarado em `data/curios/tags/item/head.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Curios consulta os modificadores ao equipar e retira a contribuição ao desfazer o vínculo. `canEquipFromUse` permite a tentativa pela mão. A instância padrão, o tick de inventário e a descrição inicializam um recipiente Iron's ausente com `ISpellContainer.create(1, true, true)`. Preserva um recipiente já presente. Guardar uma magia não dispara conjuração por si só. O item tem encantabilidade 15, permite as seis categorias de atributo, implementa `NonDamageableAnvilMergeItem` e `OffhandMagicCompatibleItem` e informa `isWisdomActiveWhileHeld=false`.

## Efeitos e parâmetros

Além de −0,10 de `ATTACK_DAMAGE` em ADD_MULTIPLIED_BASE, `resolveMergedModifiers` considera níveis positivos cujo atributo foi resolvido. Por nível, Reservoir adiciona 20 de `MAX_MANA` em ADD_VALUE. Em ADD_MULTIPLIED_BASE, Alacrity soma 0,02 à redução de recarga, Reflux 0,05 à regeneração de mana, Surge 0,02 à potência global, Attunement 0,03 à potência da escola da magia inscrita se resolvida e Tense 0,04 à redução de tempo de conjuração. Os coeficientes de `AttributeEnchantmentType` são defaults de servidor em [0, Double.MAX_VALUE]. A soma linear usa sementes por slot e encantamento. Atributos finais e seus limites passam pela API do jogo.

## Autoria, estado e rede

O portador recebe os modificadores. `AbstractCircletItem` inclui a base de `ICurioItem` e usa namespace e caminho do slot unidos com sublinhado, trocando barras por sublinhados, para criar identificadores. A magia persiste no componente do stack, os atributos acompanham o equipamento via Curios e a entidade. Sem relógio ou pacote próprio. Nível, custo de mana, recarga e alvo espacial são N/A para a contribuição passiva.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [EnchantedCirclet](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/circlets/EnchantedCirclet.java) — `static {}` @0–26, `addAdditionalModifiers(ImmutableMultimap$Builder, ItemStack, ResourceLocation)` @0–21.
- [AbstractCircletItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/circlets/AbstractCircletItem.java) — `initializeSpellContainer(ItemStack)` @0–22, `getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)` @0–109.
- [AttributeEnchantmentResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentResolver.java) — `addModifiers(ItemAttributeModifiers$Builder, ItemStack, EquipmentSlotGroup, String)` @0–136.
- [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java) — `static {}` @0–192.

## Interoperabilidade e validação

Curios chama `getAttributeModifiers`. Uma perk hipotética em `addAdditionalModifiers` atingiria a composição mágica local. Mastery deve deduplicar a ação efetiva da magia e ignorar leituras de equipamento. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, medir mudança de escola, item sem inscrição e múltiplas fontes do mesmo atributo após reconectar.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
