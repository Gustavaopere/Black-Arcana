# Explorer's Cane

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:explorers_cane` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.explorers_cane`. **Interpretação funcional** — Bengala que melhora a locomoção, oferece Long Stride e indica pontos de referência.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`AbstractOffhandMagicItem.initializeSpellContainer` preserva contêiner existente. Em stack sem componente cria uma posição para a roda, sem exigir equipamento para a flag do contêiner. `getDefaultAttributeModifiers` restringe os bônus a OFFHAND e combina encantamentos via `AttributeEnchantmentResolver`. `InitialSpellContainerHelper` acrescenta [Long Stride](../ender/long-stride.md) I travada se habilitada. A leitura da bússola e os bônus passivos não disparam a magia. `ExplorersCaneLodestoneBindRecipe` aceita exatamente a bengala e uma bússola com rastreador transferível, copia a referência e devolve uma bússola.

## Efeitos, custos e parâmetros

Velocidade de movimento +10% por ADD_MULTIPLIED_TOTAL e altura do passo +0,5 bloco por ADD_VALUE. Encantabilidade 15. `resolveCompassTarget` prioriza magnetita na mesma dimensão. Sem ela, indica a origem no End, renascimento local ou spawn compartilhado no Overworld, portal salvo antes de âncora no Nether e âncora local nas demais dimensões. Sem destino gira `0,3 × tick`. Para destino conhecido usa deslocamento XZ até o centro do bloco, girado para o referencial do jogador, e `atan2(−zLocal, xLocal)` em radianos, zero abaixo de distância² 10⁻⁶. N/A para alcance máximo, dano, custo ou recarga da indicação.

## Autoria, estado e sincronização

No inventário de ServerPlayer, `CUSTOM_DATA` guarda WasInNether e NetherPortalPos. A primeira leitura inicializa o sinal. Registra posição quando o sinal era falso e o jogador está em bloco de portal no Nether. Sair limpa o sinal. A cada `(gameTime + slotId) % 20 = 0` revalida RespawnTargetPos/Dimension e LodestonePos/Dimension/Tracked. Cama no Overworld ou âncora carregada nas demais dimensões, preservando respawn fora de chunk carregado. A magnetita é checada na dimensão e chunk disponíveis pelo rastreador. Mudanças replicam pelo menu do inventário.

## Interoperabilidade

Uma perk de mobilidade poderia modular o bônus OFFHAND de `buildBaseOffhandModifiers`. Mastery só pelo cast efetivo de Long Stride, sem crédito por amostras de posição. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/offhand/ExplorersCane.java) · `registry.ItemRegistry.<clinit>` BCI 2058–2069 para `EXPLORERS_CANE`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.offhand.ExplorersCane` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ExplorersCane` · `ExplorersCane()` · BCI 0–59
- `ExplorersCane` · `void inventoryTick(ItemStack, Level, Entity, int, boolean)` · BCI 0–106
- `ExplorersCane` · `ExplorersCane$CompassTarget resolveCompassTarget(ItemStack, Level)` · BCI 0–201
- `ExplorersCane` · `float resolveCompassAngle(ItemStack, Level, double, double, float, float)` · BCI 0–148

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar entrada no Nether, magnetita destruída, chunk descarregado, renascimento alterado e troca de mão.
