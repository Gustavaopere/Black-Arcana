# Isekai Travel Guidebook

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:isekai_travel_guidebook` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.isekai_travel_guidebook`. **Interpretação funcional** — Livro inicial de apoio que oferece duas magias e pode aparecer no baú de bônus.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`FireResistantUniqueSpellBook.initializeSpellContainer` só inicializa quando o stack ainda não tem contêiner. Cria `ISpellContainer` para a roda com exigência de equipamento, tenta adicionar cada magia travada e grava a versão imutável. A lista de origem é resolvida por `getSpells` e mantida em cache. `SpellBook.canEquipFromUse` de Iron's 3.16.4 permite equipar via uso. O slot de livro de Curios e a seleção de Iron's mediam o acesso. Disponibilidade na roda não comprova execução. `data/apprenticecodex/loot_modifiers/add_isekai_travel_guidebook_to_bonus_chest.json` seleciona `minecraft:chests/spawn_bonus_chest`. Se o modificador estiver ativo, `AddIsekaiTravelGuidebookToBonusChestModifier.doApply` acrescenta um exemplar somente se o lote gerado não contiver o livro.

## Efeitos, custos e parâmetros

Duas posições iniciais, [Healing Bloom](../nature/healing-bloom.md) e [Companion Trunk](../evocation/companion-trunk.md), ambas nível 1. Stack máximo 1, resistente ao fogo. O construtor não acrescenta atributo próprio. Alvo, área, custo e recarga de equipar são N/A. A cura ou invocação depende da execução da respectiva magia. `IsekaiTravelGuidebookServerConfig.showTooltip` padrão true controla apenas a linha de orientação.

## Autoria, estado e sincronização

O componente SPELL_CONTAINER acompanha o stack e a sincronização de equipamento. O portador seleciona e conjura. O livro não mantém projétil, cronômetro de cast ou dono separado. A inicialização não repõe posições num contêiner existente. `IsekaiTravelGuidebookConfigSyncEvents` atualiza a preferência exibida por `IsekaiTravelGuidebookTooltipState`.

## Interoperabilidade

Uma perk de aquisição em `doApply` teria de respeitar os modificadores de loot externos. Mastery somente para a magia aceita, sem crédito por gerar baú, equipar ou sincronizar. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/isekaitravelguidebook/IsekaiTravelGuidebook.java) · `registry.ItemRegistry.<clinit>` BCI 1803–1814 para `ISEKAI_TRAVEL_GUIDEBOOK`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.curios.isekaitravelguidebook.IsekaiTravelGuidebook` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `IsekaiTravelGuidebook` · `IsekaiTravelGuidebook()` · BCI 0–36
- `FireResistantUniqueSpellBook` · `void initializeSpellContainer(ItemStack)` · BCI 0–52
- `AddIsekaiTravelGuidebookToBonusChestModifier` · `ObjectArrayList<ItemStack> doApply(ObjectArrayList<ItemStack>, LootContext)` · BCI 0–39

Referência em `gametest/equipment/spellbook/GuidebookScenarios`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar baú com e sem cópia prévia, tooltip desligado, duas posições do livro e troca de portador.
