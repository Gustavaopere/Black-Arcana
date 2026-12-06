# Fortunate

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/fortunate, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/armor/attribute/fortunate.json, SHA-256 atual 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335, histórico 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335; JSON semanticamente igual. Magnitudes e parâmetros históricos mantidos. Definição stock: {"attribute": "minecraft:generic.luck", "categories": ["apotheosis:helmet", "apotheosis:chestplate", "apotheosis:leggings", "apotheosis:boots"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 1.5, "min": 0.5, "step": 0.25}, "apotheosis:epic": {"max": 3.5, "min": 1.5, "step": 0.25}, "apotheosis:mythic": {"max": 5.0, "min": 3.0, "step": 0.25}, "apotheosis:rare": {"max": 3.0, "min": 1.5, "step": 0.25}, "apotheosis:uncommon": {"max": 1.5, "min": 0.5, "step": 0.25}}}.

LUCK ADD_VALUE, base 0, faixa declarada [-1024,1024]. Player.getLuck lê atributo (0–8). GenContext.forPlayerAtPos usa getLuck; forLoot usa LootContext.getLuck se findPlayer encontra Player (THIS_ENTITY, ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY, LAST_DAMAGE_PLAYER), senão null. AffixLootModifier.doApply gate de pattern e nextFloat<=chance separado da escolha ponderada. Peso de afixo = w+round(luck*q), só positivo elegível. Host LootPool.addRandomItems calcula rolls + floor(bonusRolls*luck), depois sorteia proporcionalmente ao peso positivo; EntryBase.getWeight = max(0,floor(w+q*luck)), diferente de Apotheosis. LivingEntity.dropFromLootTable (82–114) fornece sorte do último jogador atacante quando flag booleana e player presentes. FishingHook.retrieve (129–162) passa THIS_ENTITY=hook, ATTACKING_ENTITY=owner e luck do hook + sorte viva do Player; ItemFishedEvent pode cancelar. Não aumenta todo drop, XP, dano ou chance absoluta; depende de contexto/tabela.

Composição de atributos, grupos de slot e produtor de nível já demonstrados no dossiê diferencial anterior. Produtor de nível e Malice, filtros, persistência, callsites e hashes em [dossiê físico deste lote](../../../EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Não cria cast, fonte de dano, projétil, área ou custo próprio, salvo dano do consumidor instant_health invertido expressamente descrito. Pontos observáveis não constituem autorização de hooks. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em caso de divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta sorte, sem chance universal fixa de loot.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/fortunate`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [fortunate.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/fortunate.json), Git blob `301c4041fa9bc1a96336eea80f23aa6cc285d266`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.luck`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.5 → 1.5; passo 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| uncommon | 0.5 → 1.5; passo 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| rare | 1.5 → 3; passo 0.25 | 1.5 | 2.25 | 3 | 4.5 |
| epic | 1.5 → 3.5; passo 0.25 | 1.5 | 2.5 | 3.5 | 5.5 |
| mythic | 3 → 5; passo 0.25 | 3 | 4 | 5 | 7 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[Player.getLuck(): float / Yarn getLuck](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java#L2046-L2048) lê GENERIC_LUCK, default 0, faixa [−1024,1024], sync ([registro](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L60-L62)). O afixo adiciona magnitude absoluta. [GenContext.forPlayerAtPos(RandomSource,Player,BlockPos): GenContext](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java) obtém player.getLuck(); forLoot(LootContext): GenContext usa ctx.getLuck se encontrar jogador (THIS_ENTITY, ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY, LAST_DAMAGE_PLAYER, nessa ordem) e retorna null se não encontrar. O caminho de afixos usa peso relativo max(0,w+round(luck×quality)), não multiplicador de dano/XP ou chance absoluta; [AffixLootModifier.doApply](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixLootModifier.java) separa gate de chance do pattern de tabela (nextFloat ≤ chance) da escolha ponderada por tier/sorte. No vanilla, [LootPool](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/loot/LootPool.java#L57-L98) aplica condições do pool, soma rolls e floor(bonusRolls×luck), expande entradas elegíveis e sorteia proporcionalmente ao peso positivo; [LeafEntry.Choice.getWeight(float): int](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/loot/entry/LeafEntry.java#L118-L123) usa max(0,floor(weight+quality×luck)), distinto do arredondamento do Apotheosis. [LootContextParameterSet](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/loot/context/LootContextParameterSet.java#L63-L75) armazena sorte fornecida pelo builder (default zero). Ingressos: mob loot com último jogador atacante (LivingEntity L1522–1531) passa player.getLuck; [pesca NeoForge](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/projectile/FishingHook.java.patch#L23-L46) usa sorte da vara + sorte do jogador, inclui owner no contexto e permite cancelamento via ItemFishedEvent. [LootPool patch](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/level/storage/loot/LootPool.java.patch) acrescenta configuração/freeze do pool; resultados dependem de tabelas efetivas. Exemplo: pool vanilla com entradas w=10,q=2 e w=10,q=0, sorte 3, pesos 16/10, primeira chance 16/26≈61,5% (uma escolha elegível sem outras condições). Não atribuir bônus a toda tabela ou a todo drop; luck efetiva e contexto são a fronteira apropriada.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
