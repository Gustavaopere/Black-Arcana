# Aquatic

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/aquatic, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual d3eb007b1d92a44855578dfca6dbe7ee98def374294775f883af432bd9862ada, histórico d3eb007b1d92a44855578dfca6dbe7ee98def374294775f883af432bd9862ada. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo neoforge:swim_speed, operação add_multiplied_total, categorias apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:common": {"max": 0.3, "min": 0.2}, "apotheosis:epic": {"max": 0.5, "min": 0.3}, "apotheosis:mythic": {"max": 0.7, "min": 0.4}, "apotheosis:rare": {"max": 0.5, "min": 0.3}, "apotheosis:uncommon": {"max": 0.3, "min": 0.2}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

SWIM_SPEED (ADD_MULTIPLIED_TOTAL) base 1, faixa declarada [0,1024], sync. LivingEntity.travel (251–265) multiplica fator de moveRelative pelo atributo no caminho de fluido padrão; moveInFluid com retorno true sai antes. ILivingEntityExtension.jumpInFluid e sinkInFluid usam ±0.04F multiplicado pelo atributo se WATER_TYPE, fator 1 nos demais fluidos. Modifica aceleração, não velocidade terminal universal.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta velocidade de nado por atributo.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/aquatic`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [aquatic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/aquatic.json), Git blob `5cbc730e1d1dee3cba4c5662adbb2ab7d784dead`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `neoforge:swim_speed`; operação `add_multiplied_total` (multiplicação do total). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.2 → 0.3; passo 0.01 (default) | 0.2 | 0.25 | 0.3 | 0.4 |
| uncommon | 0.2 → 0.3; passo 0.01 (default) | 0.2 | 0.25 | 0.3 | 0.4 |
| rare | 0.3 → 0.5; passo 0.01 (default) | 0.3 | 0.4 | 0.5 | 0.7 |
| epic | 0.3 → 0.5; passo 0.01 (default) | 0.3 | 0.4 | 0.5 | 0.7 |
| mythic | 0.4 → 0.7; passo 0.01 (default) | 0.4 | 0.55 | 0.7 | 1 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[NeoForgeMod.SWIM_SPEED](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/NeoForgeMod.java) é PercentageAttribute sincronizável, base 1, intervalo [0,1024]. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/LivingEntity.java.patch) adiciona o atributo ao builder de LivingEntity e multiplica o fator f5 de moveRelative em travel por SWIM_SPEED antes de mover com deltaMovement. A rota requer água, ou fluido não-lava com fallback padrão de moveInFluid; entidade afetada por fluidos e incapaz de ficar em pé sobre o fluido. Em fluidos custom que tratam moveInFluid, não se presume essa multiplicação. f5 começa em 0,02F na rota demonstrada; outros parâmetros de movimento/atrito permanecem. [ILivingEntityExtension.jumpInFluid(FluidType): void e sinkInFluid(FluidType): void](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/extensions/ILivingEntityExtension.java) ajustam delta Y em ±0,04F multiplicado pelo atributo apenas quando o tipo é WATER_TYPE, caso contrário fator 1. O método deprecated jumpInLiquid(TagKey<Fluid>) também multiplica a subida, sem esse teste de tipo no corpo mostrado. O afixo ADD_MULTIPLIED_TOTAL, isolado e base 1, fornece fator 1+m (m da tabela); não é multiplicador universal da velocidade terminal nem atribuição de velocidade a projétil. Perks devem distinguir aceleração relativa e velocidade final, não duplicar o multiplicador do host.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
