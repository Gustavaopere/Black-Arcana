# Winged

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/winged, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/armor/attribute/winged.json, SHA-256 atual cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da, histórico cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da; JSON semanticamente igual. Magnitudes e parâmetros históricos mantidos. Definição stock: {"attribute": "apothic_attributes:elytra_flight", "categories": ["apotheosis:chestplate"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:epic": 1.0, "apotheosis:mythic": 1.0}}.

ELYTRA_FLIGHT BooleanAttribute default false, sync (AA ALObjects.Attributes.lambda$static$20). ADD_VALUE +1 constante Epic/Mythic, CHEST. Exclusão bilateral com Unbound via definição deste. IItemExtensionMixin.canElytraFly e elytraFlightTick retornam atributo efetivo>0, sem solicitação de desgaste no corpo default; IItemStackExtension delega ao Item correspondente, sobrescritas podem ignorar default. AttributeEvents.affixModifiers adiciona ADD_VALUE +1 a ElytraItem sem entrada existente desse atributo. Player.tryToStartFallFlying (0–54) exige fora do chão, não em fallFlying, fora d’água, sem levitação, stack CHEST.canElytraFly; startFallFlying grava flag 7. ServerGamePacketListenerImpl.handlePlayerCommand chama tentativa e stopFallFlying se falha. LivingEntity.updateFallFlying (0–91) exige flag, fora do chão, não passageiro, sem levitação, CHEST.canElytraFly e elytraFlightTick, atualiza flag no servidor. Não garante voo sem item nem ausência de desgaste em sobrescritas; não é voo criativo, propulsão ou cast.

Composição de atributos, grupos de slot e produtor de nível já demonstrados no dossiê diferencial anterior. Produtor de nível e Malice, filtros, persistência, callsites e hashes em [dossiê físico deste lote](../../../EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Não cria cast, fonte de dano, projétil, área ou custo próprio, salvo dano do consumidor instant_health invertido expressamente descrito. Pontos observáveis não constituem autorização de hooks. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em caso de divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Habilita capacidade de voo de élitro pelo atributo Apothic Attributes; não inicia voo automaticamente.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/winged`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [winged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/winged.json), Git blob `928ef1c4c137a5eac462d7aa8dd15ac0b13a8ea1`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `apothic_attributes:elytra_flight`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | — | — | — | — | — |
| epic | 1 (constante) | 1 | 1 | 1 | 1 |
| mythic | 1 (constante) | 1 | 1 | 1 | 1 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor confirmado — Apothic Attributes 2.10.1
[ALObjects.Attributes.ELYTRA_FLIGHT](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registra BooleanAttribute default falso, sincronizável. [IItemExtensionMixin.canElytraFly(ItemStack,LivingEntity): boolean e elytraFlightTick(ItemStack,LivingEntity,int): boolean](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/IItemExtensionMixin.java) substitui defaults de IItemExtension; retorna verdadeiro se atributo efetivo ELYTRA_FLIGHT >0. A rota default não solicita desgaste nesse método; item que sobrescreva o método pode ignorar atributo. [AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) adiciona modificador de élitro para ElytraItem se não há entrada do atributo. Afixo é habilitador passivo, não ação de voo; condições vanilla/NeoForge de iniciar e sustentar voo permanecem. Distinguir permissão de voo, impulso e voo criativo. Não presumir resultado de coexistência física com outros mods.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
