# Fireproof

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/fireproof, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual 6ec968c8b40d12cb4fb6bcd433db446cce30111893baa9be974f91097e9f9201, histórico 6ec968c8b40d12cb4fb6bcd433db446cce30111893baa9be974f91097e9f9201. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.burning_time, operação add_multiplied_base, categorias apotheosis:helmet. Raridades e magnitudes declaradas: {"apotheosis:epic": {"max": -0.75, "min": -0.35, "step": -0.05}, "apotheosis:mythic": {"max": -1.0, "min": -0.6, "step": -0.05}, "apotheosis:rare": {"max": -0.4, "min": -0.2, "step": -0.05}, "apotheosis:uncommon": {"max": -0.35, "min": -0.15, "step": -0.05}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

BURNING_TIME base 1, faixa [0,1024], sync. LivingEntity.igniteForTicks (0–17) chama Entity.igniteForTicks(ceil(ticks*B)); igniteForSeconds converte floor(segundos*20). Entity.igniteForTicks só eleva o contador se novo valor excede o atual; setRemainingFireTicks direto contorna multiplicador. Reduz duração solicitada, não dano por tick nem contador existente; no novo AdventureEvents.tick ramo de queimadura solar continua setRemainingFireTicks(160), portanto não passa pelo afixo.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Diminui tempo de combustão; não é imunidade universal ao fogo.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/fireproof`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [fireproof.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/fireproof.json), Git blob `c73cf3daf3583d82869f87dc4ee3f9b54aac3872`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.burning_time`; operação `add_multiplied_base` (fração multiplicativa da base de composição). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | -0.15 → -0.35; passo -0.05 | -0.15 | -0.25 | -0.35 | -0.55 |
| rare | -0.2 → -0.4; passo -0.05 | -0.2 | -0.3 | -0.4 | -0.6 |
| epic | -0.35 → -0.75; passo -0.05 | -0.35 | -0.55 | -0.75 | -1.15 |
| mythic | -0.6 → -1; passo -0.05 | -0.6 | -0.8 | -1 | -1.4 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L30-L33) registra GENERIC_BURNING_TIME, base 1, faixa [0,1024], sync. [LivingEntity.igniteForTicks(int): void / Yarn setOnFireForTicks](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L3679-L3682) passa ao método da superclasse o teto inteiro de ticks solicitados × B (atributo efetivo). [Entity.igniteForSeconds(float): void e igniteForTicks(int): void / Yarn setOnFireFor e setOnFireForTicks](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/Entity.java#L790-L814) convertem segundos por floor(segundos×20) e só substituem o contador de fogo se a nova duração for maior que o restante. Atribuição direta por setRemainingFireTicks(int) (Yarn setFireTicks) não atravessa o multiplicador; equipar o afixo não reescala retroativamente o contador. No tick base (L694–710), entidade não imune em combustão recebe dano onFire de 1 quando contador %20==0 e não está em lava, decrementando um tick; ramo de imunidade ao fogo decrementa 4. [Patch NeoForge de Entity](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/Entity.java.patch#L60-L75) acrescenta fluidos capazes de extinguir; não altera a escala de igniteForTicks no patch consultado. Exemplo isolado, modificador −0,75 sobre base 1 → B=0,25 e ignição solicitada de 100 ticks → 25 ticks se não houver duração restante maior. B=0 impede incremento por duração positiva nessa rota, sem extinguir fogo existente nem imunizar dano instantâneo de lava, raio ou outros tipos. Não reutilizar como imunidade geral a dano de fogo.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
