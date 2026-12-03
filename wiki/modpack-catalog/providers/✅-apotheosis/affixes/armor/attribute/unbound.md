# Unbound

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
