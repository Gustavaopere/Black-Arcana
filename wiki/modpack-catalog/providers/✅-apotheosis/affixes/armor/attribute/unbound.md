# Unbound

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/unbound, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/armor/attribute/unbound.json, SHA-256 atual 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63, histórico 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63; JSON semanticamente igual. Magnitudes e parâmetros históricos mantidos. Definição stock: {"attribute": "neoforge:creative_flight", "categories": ["apotheosis:chestplate"], "definition": {"affix_type": "stat", "exclusive_set": ["apotheosis:armor/attribute/winged"], "weights": {"pinnacle": {"quality": 0.2, "weight": 1}}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:mythic": 1.0}}.

CREATIVE_FLIGHT BooleanAttribute default false, sync, sanitizeValue retorna 0 para NaN/valor<=0, 1 para positivo. ADD_VALUE +1 constante; Mythic, Pinnacle com peso base 1 qualidade .2; exclusão bilateral com Winged na seleção. IPlayerExtension.mayFly retorna abilities.mayfly OR atributo>0. ServerGamePacketListenerImpl.handlePlayerAbilities (0–44) assegura thread e grava flying = intenção && mayFly; ServerPlayer.doTick (472–501) desliga flying e chama onUpdateAbilities se perde permissão. LocalPlayer.aiStep consulta mayFly. Não inicia voo automaticamente, não retira permissão de game mode, não concede voo de élitro. Alvo Player; sem distância, custo, duração em ticks ou projétil próprios.

Composição de atributos, grupos de slot e produtor de nível já demonstrados no dossiê diferencial anterior. Produtor de nível e Malice, filtros, persistência, callsites e hashes em [dossiê físico deste lote](../../../EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Não cria cast, fonte de dano, projétil, área ou custo próprio, salvo dano do consumidor instant_health invertido expressamente descrito. Pontos observáveis não constituem autorização de hooks. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em caso de divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Solicita atributo de voo criativo; loot mítico restrito a Pinnacle.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/unbound`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [unbound.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/unbound.json), Git blob `9eca3f1beb5061fe667c254e4d9f7b411eacb527`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `neoforge:creative_flight`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Pinnacle: peso base 1, qualidade 0,2; demais tiers zero; exclusividade declarada com `apotheosis:armor/attribute/winged`. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | — | — | — | — | — |
| epic | — | — | — | — | — |
| mythic | 1 (constante) | 1 | 1 | 1 | 1 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[NeoForgeMod.CREATIVE_FLIGHT](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/NeoForgeMod.java) registra BooleanAttribute false, sync. [BooleanAttribute.sanitizeValue(double): double](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/BooleanAttribute.java) retorna 0 para NaN ou valor ≤0 e 1 para valor positivo; convenções documentadas ADD_VALUE +1 habilita, ADD_MULTIPLIED_TOTAL −1 força desligamento. [IPlayerExtension.mayFly(): boolean](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/extensions/IPlayerExtension.java) retorna abilities.mayfly OU atributo >0; não desabilita voo concedido pelo game mode. O [patch Player](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/player/Player.java.patch) adiciona o atributo ao jogador e usa mayFly no ramo de proteção contra queda. [ServerGamePacketListenerImpl.handlePlayerAbilities(ServerboundPlayerAbilitiesPacket): void](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/server/network/ServerGamePacketListenerImpl.java.patch) limita flying à intenção de voo E mayFly, após ensureRunningOnSameThread; a permissão também é consultada no teste de voo indevido. [ServerPlayer.java.patch](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/server/level/ServerPlayer.java.patch) desliga abilities.flying e chama onUpdateAbilities quando flying=true e mayFly=false. [LocalPlayer.java.patch](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/client/player/LocalPlayer.java.patch) usa mayFly na lógica local de voo. Logo o bônus é permissão de voo de jogador, não início automático nem voo de élitro. Não interferir com permissões do game mode ou replicar autoridade cliente/servidor. A exclusividade com Winged é filtro de seleção do afixo, não prova de saneamento universal.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
