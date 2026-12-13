# Explorer's Codex

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:explorers_codex` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.explorers_codex`. **Interpretação funcional** — Livro de exploração com quatro magias predefinidas e reserva adicional de mana.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`FireResistantUniqueSpellBook.initializeSpellContainer` só inicializa quando o stack ainda não tem contêiner. Cria `ISpellContainer` para a roda com exigência de equipamento, tenta adicionar cada magia travada e grava a versão imutável. A lista de origem é resolvida por `getSpells` e mantida em cache. `SpellBook.canEquipFromUse` de Iron's 3.16.4 permite equipar via uso. O slot de livro de Curios e a seleção de Iron's mediam o acesso. Disponibilidade na roda não comprova execução.

## Efeitos, custos e parâmetros

Quatro posições iniciais, sem extras, na ordem [Assist Wings](../ender/assist-wings.md), [Terra Resonance](../nature/terra-resonance.md), [Sense Evil](../holy/sense-evil.md) e [Remote Eye](../ender/remote-eye.md), todas no nível 1. `withSpellbookAttributes` declara +50 MAX_MANA por ADD_VALUE quando equipado. Item único por stack, resistente ao fogo. Mana gasta, recarga, área e alvo do ato de equipar são N/A. Para a execução, conferir cada magia e modificadores do portador.

## Autoria, estado e sincronização

O componente SPELL_CONTAINER acompanha o stack e a sincronização de equipamento. O portador seleciona e conjura. O livro não mantém projétil, cronômetro de cast ou dono separado. A inicialização não repõe posições num contêiner existente.

## Interoperabilidade

Uma perk de reserva poderia observar `withSpellbookAttributes`. Mastery conta uma vez a magia aceita, sem gerar quatro créditos ao equipar. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/explorerscodex/ExplorersCodex.java) · `registry.ItemRegistry.<clinit>` BCI 1786–1797 para `EXPLORERS_CODEX`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.curios.explorerscodex.ExplorersCodex` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ExplorersCodex` · `ExplorersCodex()` · BCI 0–95
- `FireResistantUniqueSpellBook` · `void initializeSpellContainer(ItemStack)` · BCI 0–52
- `SpellBook` · `boolean canEquipFromUse(SlotContext, ItemStack)` · BCI 0–1

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar quatro seleções, troca do slot Curios, limite de mana e stack com componente anterior.
