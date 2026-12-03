# Timekeeping

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta redução de cooldowns que usam AbilityCooldowns; não reduz automaticamente cooldowns de outros mods.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/timekeeping`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [timekeeping.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/timekeeping.json), Git blob `7369c222b080c76627eda3c1f5fb79dba23143c2`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `apothic_attributes:cooldown_reduction`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | 0.01 → 0.05; passo 0.005 | 0.01 | 0.03 | 0.05 | 0.09 |
| epic | 0.05 → 0.075; passo 0.005 | 0.05 | 0.065 | 0.075 | 0.1 |
| mythic | 0.05 → 0.1; passo 0.005 | 0.05 | 0.075 | 0.1 | 0.15 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor confirmado — Apothic Attributes 2.10.1
[ALObjects.Attributes.COOLDOWN_REDUCTION](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registra base 0, mínimo −10, máximo 0,95, sincronizável. [AbilityCooldowns.applyCDR(LivingEntity,int): int](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.java) preserva B≤0; para B>0, S=B×(1−cdr), retorna 1 se S<1, senão Math.round(S) convertido a int. O atributo é lido na consulta, não armazenado como duração pelo afixo. Exemplo B=100 ticks e cdr=0,05: aproximadamente 95 ticks. [CooldownTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/CooldownTracker.java) armazena timestamp por ResourceLocation; isOnCooldown testa lastApplied + cooldownTicks ≥ gameTime; getRemaining retorna max(0,diferença). Na igualdade pode reportar 0 restante e ainda estar em cooldown. startCooldown grava gameTime; clear remove; prune descarta entradas após 288.000 ticks (4 h). API documentada server-side; estado por entidade, copy-on-death e sem sync cliente conforme contrato declarado. Não cria cooldown, carga ou recurso por si só. Não supor que cooldowns do Iron's ou Black Arcana usem a API.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
