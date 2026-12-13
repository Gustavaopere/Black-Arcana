# Spellcaster Ammo Pouch

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Guarda componentes de conjuração, alimenta casts e aumenta a probabilidade de devolver o recipiente vazio.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `SPELLCASTER_AMMO_POUCH` → `apprenticecodex:spellcaster_ammo_pouch`. Encaixe declarado em `data/curios/tags/item/belt.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

A pilha aceita interação de inventário secundária para inserir ou retirar. Reconhece `data/apprenticecodex/tags/item/spellcaster_ammo_pouch_storable.json`, com sete tipos de rodada mágica e respectivas cápsulas vazias no JAR. `ItemEntityPickupEvent.Pre` HIGH exige bolsa equipada, item aceito e `Owner` do item ausente ou igual ao jogador. Desvia primeiro para bolsas equipadas, sinaliza e conta na estatística só a quantidade inserida. Descarta a entidade e nega a coleta ordinária apenas quando esvaziou.

## Efeitos e parâmetros

Capacidade de 1 024 unidades no total. Insere o mínimo entre espaço restante e quantidade fornecida. Na retirada manual prioriza a tag `SPELLCASTER_EMPTY_CASINGS`, depois menor quantidade e primeira em empate. Retira no máximo uma pilha normal. Para consumo por tipo, `SpellGunCastEvent` contabiliza bolsas mais inventário solto e mão secundária. Busca primeiro nas bolsas equipadas, depois nas do inventário e mão secundária antes de recorrer às unidades soltas. Uma solicitação de consumo remove uma unidade.

Quando a política do consumidor delega a `EmptyCasingReturnPolicy` e o tipo tem recipiente, o teste é `nextFloat() < 0,9` com bolsa equipada e `< 0,2` sem ela. O retorno prioriza bolsas acessíveis, depois inventário e descarte no mundo do excedente. Múltiplas bolsas não somam probabilidades. Área, dano, nível, custo de mana e recarga próprios são N/A para esta reserva.

## Autoria, estado e rede

O conteúdo acompanha a pilha em `CUSTOM_DATA`, `AmmoPouch.Contents` com `ItemId` e `Count`. A inserção compara item e componentes, mas o formato gravado não descreve componentes arbitrários da pilha original. O dono do inventário efetua o gasto. O resultado de coleta é do evento do host, o cast e a restituição são processados para `ServerPlayer`.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [SpellcasterAmmoPouch](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterammopouch/SpellcasterAmmoPouch.java) — `addToPouch(ItemStack, ItemStack)` @0–132, `removeStackFromPouch(ItemStack)` @0–89, `withAccessiblePouch(Player, Predicate)` @0–89, `findRemovalCandidateEntry(List)` @0–66, `readContents(ItemStack)` @0–253, `writeContents(ItemStack, List)` @0–181.
- [SpellcasterAmmoPouchPickupEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcasterammopouch/SpellcasterAmmoPouchPickupEvent.java) — `onEntityItemPickup(ItemEntityPickupEvent$Pre)` @0–100.
- [SpellGunCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellGunCastEvent.java) — `countAvailableAmmo(Player, Inventory, Item)` @0–23, `consumeAmmo(ServerPlayer, Inventory, Item, SpellGunCastEvent$EmptyCasingReturnPolicy)` @0–53, `tryGiveEmptyCasing(ServerPlayer, Inventory, Item, SpellGunCastEvent$EmptyCasingReturnPolicy)` @0–83.
- [EmptyCasingReturnPolicy](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ammo/EmptyCasingReturnPolicy.java) — `resolveReturnChance(Player)` @0–14, `shouldReturnEmptyCasing(Player)` @0–22.

## Interoperabilidade e validação

As consultas de quantidade e o evento de coleta são reais. Capacidade e chance de retorno são eixos de perk distintos. Alterar só a contagem disponível deixa o consumo divergente. Mastery deve correlacionar o débito com o cast aceito, sem transformar devolução em novo uso. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, testar proprietário de coleta, capacidade parcial, duas bolsas, componentes personalizados, devolução e inventário cheio.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
