# Lengthy

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/lengthy, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/lengthy.json; SHA-256 atual 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71, histórico 3544e09b9b08c9c5fe01e60ade50f698ceff5a0e3eccbfb3f069e29b54dd3b71; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:player.entity_interaction_range", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 1.5, "min": 0.5, "step": 0.25}, "apotheosis:epic": {"max": 2.5, "min": 1.0, "step": 0.25}, "apotheosis:mythic": {"max": 3.0, "min": 1.5, "step": 0.25}, "apotheosis:rare": {"max": 2.5, "min": 0.75, "step": 0.25}, "apotheosis:uncommon": {"max": 1.5, "min": 0.5, "step": 0.25}}}.

ENTITY_INTERACTION_RANGE ADD_VALUE, base 3, [0,64], sync; melee_weapon/trident MAINHAND, blocos de alcance. Player.entityInteractionRange lê valor vivo. canInteractWithEntity(Entity,double) rejeita removed, delega overload AABB; este testa distância quadrática olho à caixa estritamente <(R+d)^2. ServerGamePacketListenerImpl.handleInteract assegura thread, resolve alvo no ServerLevel, world border, AABB com d=1 e dispatch. Handler onAttack rejeita ItemEntity, ExperienceOrb, self, AbstractArrow não atacável, testa item habilitado e chama ServerPlayer.attack. Cliente GameRenderer.pick usa max(R_block,R_entity) para raycast, encurta ao bloco encontrado e seleciona hit de entidade mais próximo, filterHitResult testa alcance próprio sem tolerância do servidor; não é bypass de oclusão no cliente. Não altera BLOCK_INTERACTION_RANGE, raio sweep, voo de projétil ou alcance universal de magia; outros mods podem ter validações próprias.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/lengthy`; codec `apotheosis:attribute`, tipo stat. [lengthy.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/lengthy.json) blob Git SHA-1 `67525f568b041417abbb0fb6a92c025dbf27899b`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `minecraft:player.entity_interaction_range`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.5 → 1.5 / 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| uncommon | 0.5 → 1.5 / 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| rare | 0.75 → 2.5 / 0.25 | 0.75 | 1.75 | 2.5 | 4.25 |
| epic | 1 → 2.5 / 0.25 | 1 | 1.75 | 2.5 | 4 |
| mythic | 1.5 → 3 / 0.25 | 1.5 | 2.25 | 3 | 4.5 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

PLAYER_ENTITY_INTERACTION_RANGE base 3, [0,64], tracked; ADD_VALUE m em blocos. [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getEntityInteractionRange(): double lê efetivo; canInteractWithEntity(Entity,double): boolean rejeita removida e delega caixa; canInteractWithEntityIn(Box,double): boolean testa distância quadrática mínima do olho à bounding box estritamente menor que (range+adicional)². [ServerPlayNetworkHandler.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/server/network/ServerPlayNetworkHandler.java) onPlayerInteractEntity: exige entidade no mundo do servidor, world border e canInteractWithEntityIn(box,1.0); dispatch de ataque/interação, ataque rejeita itens, XP, self e certos projéteis, exige item habilitado. [Player.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/player/Player.java.patch) attack adiciona AttackEntityEvent e onLeftClickEntity. Bônus de alcance não substitui filtros, hitbox/raycast cliente ou verificações de outros mods. Não altera alcance de blocos (ficha Breaker Lengthy separada), raio de sweep, voo de projétil ou alcance universal de magias.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
