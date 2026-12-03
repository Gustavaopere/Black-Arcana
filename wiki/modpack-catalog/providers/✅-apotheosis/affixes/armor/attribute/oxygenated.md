# Oxygenated

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta bônus de oxigênio; não declara respiração aquática incondicional.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/oxygenated`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [oxygenated.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/oxygenated.json), Git blob `a0ef87688bd22f1a090a74c15920793a2857bbeb`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.oxygen_bonus`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | 0.2 → 0.3; passo 0.01 (default) | 0.2 | 0.25 | 0.3 | 0.4 |
| rare | 0.35 → 0.5; passo 0.01 (default) | 0.35 | 0.43 | 0.5 | 0.65 |
| epic | 0.55 → 0.7; passo 0.01 (default) | 0.55 | 0.63 | 0.7 | 0.85 |
| mythic | 0.85 → 1.25; passo 0.01 (default) | 0.85 | 1.05 | 1.25 | 1.65 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L78-L80) registra GENERIC_OXYGEN_BONUS, default 0, faixa [0,1024], sync. [LivingEntity.decreaseAirSupply(int): int / Yarn getNextAirUnderwater](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L570-L585) usa O efetivo (0 se instância ausente). Se O>0 e nextDouble ≥1/(O+1), conserva ar; caso contrário consome uma unidade. A probabilidade nominal de consumo é p=1/(1+O); para O=1,25, p≈44,44%, não reserva de ar ilimitada. increaseAirSupply(int) recupera até 4 por chamada, limitado ao máximo. **NeoForge 21.1.248:** [patch LivingEntity.baseTick](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/LivingEntity.java.patch#L43-L56) desativa o ramo vanilla e chama CommonHooks.onLivingBreathe com consumo (ar−decreaseAirSupply(ar)) e recarga (increaseAirSupply(ar)−ar). [CommonHooks](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/CommonHooks.java#L1382-L1419) trata ar na altura dos olhos e coluna de bolhas como respiráveis; Water Breathing, fluido em que não pode afogar e jogador invulnerável permitem respirar sem recarregar quando não é ar. [ILivingEntityExtension.canDrownInFluidType](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/common/extensions/ILivingEntityExtension.java#L49-L58) usa canBreatheUnderwater em água, delega outros fluidos. [LivingBreatheEvent](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/event/entity/living/LivingBreatheEvent.java) não cancelável permite alterar canBreathe, consumo e recarga (valores ≥0). Após evento, consome ou recarrega limitado ao máximo; quando ar≤0, posta [LivingDrownEvent](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/src/main/java/net/neoforged/neoforge/event/entity/living/LivingDrownEvent.java) cancelável, default ativo para ar≤−20, 2 pontos de dano tipo drown e 8 bolhas. Se evento não cancelado e ativo, zera ar e aplica dano apenas se quantidade positiva. Outros handlers podem alterar o resultado. Afixo atua na probabilidade de consumo, não diretamente no tipo/dano de afogamento; não afirmar duração determinística nem respiração universal. Sem criar pipeline paralelo.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
