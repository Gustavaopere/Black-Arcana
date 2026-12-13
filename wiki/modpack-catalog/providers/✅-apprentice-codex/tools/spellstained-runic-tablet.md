# Spell-stained Runic Tablet

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:spellstained_runic_tablet` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.spellstained_runic_tablet`. **Interpretação funcional** — Livro de oito posições que converte a composição de magias em atributos do portador.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`getAttributeModifiers` mantém os atributos de SpellBook e acrescenta os calculados apenas em Curios.SPELLBOOK_SLOT. `collectSpellStats` requer ISpellContainer com magias ativas. Soma por posição ativa, identifica a raridade por `SpellData.getRarity` e a escola pela magia. Contagem por ID da escola independe de existir atributo de potência para ela.

## Efeitos, custos e parâmetros

`SpellStainedRunicTabletServerConfig`. Valores nos índices de raridade 0 comum, 1 incomum, 2 raro, 3 épico, 4 lendário, demais mythicOver. Raridade nula usa comum.

- MAX_MANA via ADD_VALUE soma respectivamente 10, 10, 10, 15, 20, 50.
- SPELL_POWER via ADD_MULTIPLIED_BASE soma 0, 0, 0, 0, 0,01, 0,01.
- Atributo resolvido por `MagicTools.resolveSchoolPowerAttribute` com chave registrada soma por chave 0,01, 0,01, 0,01, 0,02, 0,02, 0,05. Só aplica ADD_MULTIPLIED_BASE se o total positivo ou módulo do negativo atingir o respectivo limiar, ambos 0,05 (0–10000).
- Para D escolas distintas ≥5 aplica COOLDOWN_REDUCTION de `0,02D−0,05`. Para M, maior contagem de magias de uma escola, ≥4 aplica CAST_TIME_REDUCTION de `0,05M−0,10`. Ambos ADD_MULTIPLIED_BASE. Abaixo do mínimo dá zero. Bônus, termos de escala e limiares de contagem configuráveis de −10000 a 10000, contagens inteiras. Valores nulos em magnitude são omitidos.

Alcance, projétil, dano, duração, custo e recarga próprios são N/A ao equipar. O consumidor é o cálculo de atributos do jogador e suas magias.

## Autoria, estado e sincronização

Item unitário resistente ao fogo. O componente da magia acompanha o livro e a sincronização do equipamento. No recálculo os IDs incluem slot, índice e chave sanitizada sob `apprenticecodex:spellstained_runic_tablet/`. A leitura para tooltip não cria bônus ou novos casts.

## Interoperabilidade

Uma perk de diversidade poderia ler D em `buildDynamicSpellbookAttributes` mantendo o limiar por atributo. Deduplicar Mastery pela magia efetiva, nunca por posição preenchida ou recálculo. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellstainedrunictablet/SpellStainedRunicTablet.java) · `registry.ItemRegistry.<clinit>` BCI 1820–1831 para `SPELLSTAINED_RUNIC_TABLET`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.curios.spellstainedrunictablet.SpellStainedRunicTablet` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `SpellStainedRunicTablet` · `Multimap<Holder<Attribute>, AttributeModifier> getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)` · BCI 0–72
- `SpellStainedRunicTablet` · `SpellStainedRunicTablet$SpellStats collectSpellStats(ItemStack)` · BCI 0–300
- `SpellStainedRunicTablet` · `Multimap<Holder<Attribute>, AttributeModifier> buildDynamicSpellbookAttributes(SlotContext, ItemStack)` · BCI 0–268
- `SpellStainedRunicTablet` · `boolean shouldApplySchoolSpellPowerBonus(double, SpellStainedRunicTabletServerConfig$Values)` · BCI 0–46
- `SpellStainedRunicTabletServerConfig` · `SpellStainedRunicTabletServerConfig define(ModConfigSpec$Builder)` · BCI 0–330

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar livro vazio, quatro da mesma escola, cinco distintas, atributo ausente e penalidade configurada.
