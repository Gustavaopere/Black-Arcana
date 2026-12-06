# Elastic

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/elastic, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual 6d4dd518b2bde2a20b672750b6e8b2dbf5c65c362704f1ca04650518b27ce706, histórico 6d4dd518b2bde2a20b672750b6e8b2dbf5c65c362704f1ca04650518b27ce706. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.step_height, operação add_value, categorias apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:common": 0.5, "apotheosis:epic": {"max": 1.5, "min": 0.5, "step": 0.25}, "apotheosis:mythic": {"max": 2.0, "min": 1.0, "step": 0.25}, "apotheosis:rare": {"max": 1.5, "min": 0.5, "step": 0.25}, "apotheosis:uncommon": 0.5}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

STEP_HEIGHT base 0.6, faixa [0,10]. LivingEntity.maxUpStep lê atributo (1–8), com piso 1 quando passageiro controlador Player; Entity.collide usa altura na coleta de candidatos e resolução de colisão (127,186,242). Afixo ADD_VALUE modifica teto de degrau, não salto/teleporte. Mudança material: Steadfast/Surefooted 8.9.0 podem limitar bônus positivo de STEP_HEIGHT na leitura getAttributeValue; instância armazenada não é alterada. Ver dossiê dos toggles.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta altura de transposição de degraus.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/elastic`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [elastic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/elastic.json), Git blob `2931ca7f81e3a60e769c06281b2334f2feeabfc4`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.step_height`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.5 (constante) | 0.5 | 0.5 | 0.5 | 0.5 |
| uncommon | 0.5 (constante) | 0.5 | 0.5 | 0.5 | 0.5 |
| rare | 0.5 → 1.5; passo 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| epic | 0.5 → 1.5; passo 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| mythic | 1 → 2; passo 0.25 | 1 | 1.5 | 2 | 3 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L93-L95) registra GENERIC_STEP_HEIGHT, default 0,6 bloco, faixa [0,10], sincronizável. [LivingEntity.maxUpStep(): float / Yarn getStepHeight](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L3664-L3668) lê o atributo; com passageiro controlador Player, usa max(valor,1). [Entity.collide(Vec3): Vec3 / Yarn adjustMovementForCollisions](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/Entity.java#L1200-L1250) primeiro resolve colisão normal; tenta degrau somente se altura efetiva >0, está no chão ou houve colisão descendente e existe bloqueio horizontal. Considera formas de colisão numa caixa estendida pela altura, coleta diferenças de altura não negativas até o teto (exclui o Y da resolução inicial), ordena os candidatos e aceita o primeiro que melhore o deslocamento horizontal quadrático. Caso nenhum melhore, mantém resolução inicial. Bônus +1,5 com base 0,6 → teto 2,1 blocos antes de outros modificadores/limites; não garante atravessar obstáculo com teto baixo, teleporte, salto ou aumento de alcance. [Patch Player](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/player/Player.java.patch#L225-L236) conserva maxUpStep na lógica de evitar a borda ao agachar. Não duplicar resolução de colisão para futuras perks.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
