# Gravitational

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/gravitational, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual cb15e897fd3857703b7563ec591efb13afa97b45b2e6ddafb9ffab704c29a35d, histórico cb15e897fd3857703b7563ec591efb13afa97b45b2e6ddafb9ffab704c29a35d. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.gravity, operação add_multiplied_total, categorias apotheosis:chestplate. Raridades e magnitudes declaradas: {"apotheosis:common": {"max": -0.2, "min": -0.1, "step": -0.01}, "apotheosis:epic": {"max": -0.35, "min": -0.15, "step": -0.01}, "apotheosis:mythic": {"max": -0.5, "min": -0.2, "step": -0.01}, "apotheosis:rare": {"max": -0.3, "min": -0.15, "step": -0.01}, "apotheosis:uncommon": {"max": -0.25, "min": -0.1, "step": -0.01}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

GRAVITY base 0.08, faixa [-1,1], ADD_MULTIPLIED_TOTAL. LivingEntity.getDefaultGravity lê atributo; Entity.getGravity retorna 0 se noGravity, senão default virtual; applyGravity subtrai G de Y. travel (7–53) limita G a min(G,0.01) em queda com Slow Falling; movimento normal usa G e levitação tem ramo próprio. getFluidFallingAdjustedMovement (0–100) retorna vetor inalterado quando G=0 ou sprint, em regra subtrai G/16 de Y; ramo de ajuste próximo do limiar retorna Y=-0.003. Não é força aplicada a projéteis nem fator universal de queda.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Diminui gravidade por multiplicação do total; não é cast de levitação.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/gravitational`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [gravitational.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/gravitational.json), Git blob `b08ca05135b4d333708e3aaf59545a716cfe02c1`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.gravity`; operação `add_multiplied_total` (multiplicação do total). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | -0.1 → -0.2; passo -0.01 | -0.1 | -0.15 | -0.2 | -0.3 |
| uncommon | -0.1 → -0.25; passo -0.01 | -0.1 | -0.18 | -0.25 | -0.4 |
| rare | -0.15 → -0.3; passo -0.01 | -0.15 | -0.23 | -0.3 | -0.45 |
| epic | -0.15 → -0.35; passo -0.01 | -0.15 | -0.25 | -0.35 | -0.55 |
| mythic | -0.2 → -0.5; passo -0.01 | -0.2 | -0.35 | -0.5 | -0.8 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L50-L53) registra GENERIC_GRAVITY, default +0,08 (magnitude de aceleração aplicada para baixo), faixa [−1,1], sync. [LivingEntity.getDefaultGravity(): double / Yarn getGravity](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L2201-L2204) lê o atributo, enquanto [Entity.getGravity(): double / Yarn getFinalGravity](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/Entity.java#L1537-L1549) retorna zero se noGravity, senão o default virtual; applyGravity subtrai G de velocidade Y. [LivingEntity.travel(Vec3): void](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L2214-L2341) usa a gravidade efetiva; se velocidade Y≤0 e Slow Falling, G=min(G,0,01). No movimento comum sem levitação e em lado lógico de movimento, subtrai G do Y antes de drag (0,98F no caso normal); levitação usa correção própria, cliente sem chunk carregado usa fallback. Em água/lava, [getFluidFallingAdjustedMovement(double,boolean,Vec3): Vec3 / Yarn applyFluidMovingSpeed](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L2389-L2402) normalmente subtrai G/16 se não sprintando e G≠0 (ramo especial −0,003 perto do limite); lava ainda subtrai G/4 quando G≠0. Voo de élitro usa G×(−1+0,75×fator de pitch/olhar). [Player.travel](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java#L1524-L1546) restaura Y a 0,6×Y anterior no voo criativo sem veículo. [Apothic Attributes EntityMixin](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/EntityMixin.java), blob 943fea2b6dd83f5b93aceee23a257aff678ad8ea, modifica argumento yMotion negativo de LivingEntity no HEAD de Entity.checkFallDamage(DZLnet/minecraft/world/level/block/state/BlockState;Lnet/minecraft/core/BlockPos;)V: escala por atributo bruto G/0,08; se G≤0,01 zera o argumento. [Entity.checkFallDamage / Yarn fall](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/Entity.java#L1582-L1598) acumula distância de queda com esse deslocamento negativo quando não no chão; ao pousar, entrega distância acumulada ao bloco e reseta. [Block.onLandedUpon / equivalente Mojang fallOn](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/block/Block.java#L551-L553) encaminha caso padrão com multiplicador 1 e tipo fall. [LivingEntity.calculateFallDamage(float,float): int / Yarn computeFallDamage](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L1657-L1677) retorna 0 para tag FALL_DAMAGE_IMMUNE, senão ceil((distância−safeFallDistance)×multiplicador×atributo fall_damage_multiplier); só chama dano se >0. [Patch NeoForge](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/LivingEntity.java.patch#L349-L360) chama onLivingFall antes, com cancelamento e parâmetros alteráveis; Player pode ignorar queda por mayFly. Exemplo G=0,04 reduz aceleração comum em relação a base 0,08 e escala argumento de acumulação de queda por 0,5, sem significar dano final exatamente metade. Efeito depende de ramo, movimento, bloco, eventos e atributos; não confundir com levitação, proteção fixa ou alteração de projéteis. Não duplicar o mixin de queda.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
