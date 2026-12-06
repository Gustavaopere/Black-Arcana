# Stalwart

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/stalwart, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual c1efa9cefa5bf71e86960595cabc1864b0477456b952ad373996be3441f7ba35, histórico c1efa9cefa5bf71e86960595cabc1864b0477456b952ad373996be3441f7ba35. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.knockback_resistance, operação add_value, categorias apotheosis:helmet, apotheosis:chestplate, apotheosis:leggings, apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:epic": {"max": 0.2, "min": 0.15}, "apotheosis:mythic": {"max": 0.35, "min": 0.25}, "apotheosis:rare": {"max": 0.1, "min": 0.05}, "apotheosis:uncommon": {"max": 0.1, "min": 0.05}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

KNOCKBACK_RESISTANCE base 0, faixa [0,1], ADD_VALUE. LivingEntity.knockback (0–55) chama CommonHooks.onLivingKnockBack, retorna se cancelado, lê força e ratios X/Z do evento e multiplica força por 1-resistência; se <=0 não aplica impulso. Não generalizar para explosão, teleporte ou setDeltaMovement arbitrário.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta resistência a knockback; não implica imunidade à movimentação forçada.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/stalwart`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [stalwart.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/stalwart.json), Git blob `92630f3a09c5e02037f168a9a34a09fd816c52a9`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.knockback_resistance`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | 0.05 → 0.1; passo 0.01 (default) | 0.05 | 0.08 | 0.1 | 0.15 |
| rare | 0.05 → 0.1; passo 0.01 (default) | 0.05 | 0.08 | 0.1 | 0.15 |
| epic | 0.15 → 0.2; passo 0.01 (default) | 0.15 | 0.18 | 0.2 | 0.25 |
| mythic | 0.25 → 0.35; passo 0.01 (default) | 0.25 | 0.3 | 0.35 | 0.45 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[LivingEntity.knockback(double,double,double): void, patch NeoForge](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/LivingEntity.java.patch) chama CommonHooks.onLivingKnockBack antes de calcular resistência. Cancelamento encerra a chamada; o evento pode alterar strength e ratios X/Z. Após o evento, força efetiva = força recebida do evento × (1−atributo KNOCKBACK_RESISTANCE). O ramo de impulso só é alcançado se a força efetiva não for ≤0. Exemplo isolado: resistência efetiva 0,35 e força do evento 1 → 0,65; resistência 1 elimina força positiva nessa rota. O afixo soma pontos ao atributo, não aplica força por si próprio; clamp e outros modificadores são do host. Não generalizar para explosão (atributo distinto), teleporte, setDeltaMovement arbitrário ou eventos externos; não duplicar a redução em perk. O escopo do afixo é o redutor escalar do knockback, não a implementação completa de movimentação.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
