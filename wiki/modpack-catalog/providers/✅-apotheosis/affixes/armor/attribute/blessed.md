# Blessed

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/blessed, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual 7922f4258703964f22eb46007b24fe31dd1135d3bd521c2cf02ae257ad48357c, histórico 7922f4258703964f22eb46007b24fe31dd1135d3bd521c2cf02ae257ad48357c. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.max_health, operação add_value, categorias apotheosis:helmet, apotheosis:chestplate, apotheosis:leggings, apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:common": {"max": 4.0, "min": 2.0, "step": 0.25}, "apotheosis:epic": {"max": 8.0, "min": 3.0, "step": 0.25}, "apotheosis:mythic": {"max": 8.0, "min": 5.0, "step": 0.25}, "apotheosis:rare": {"max": 6.0, "min": 3.0, "step": 0.25}, "apotheosis:uncommon": {"max": 5.0, "min": 2.0, "step": 0.25}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

MAX_HEALTH base 20, faixa declarada [1,1024], sync. LivingEntity.getMaxHealth lê valor; setHealth limita [0,max]; refreshDirtyAttributes chama onAttributeUpdated, que reduz vida acima do máximo (0–28). Mixin Apotheosis apoth_cacheLastHealthPct HEAD e apoth_updateHealthPct TAIL de detectEquipmentUpdates preservam proporção apenas para não-Player com vida/máximo positivos; não é heal. Jogador não recebe cura automática ao equipar. Exemplo não-Player 12/20 -> 16.8/28.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta vida máxima; em não-jogadores, preserva a fração de vida na troca de equipamento.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/blessed`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [blessed.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/blessed.json), Git blob `bbfb43120befa2a6eb94b134058585a3b6c1d009`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.max_health`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 2 → 4; passo 0.25 | 2 | 3 | 4 | 6 |
| uncommon | 2 → 5; passo 0.25 | 2 | 3.5 | 5 | 8 |
| rare | 3 → 6; passo 0.25 | 3 | 4.5 | 6 | 9 |
| epic | 3 → 8; passo 0.25 | 3 | 5.5 | 8 | 13 |
| mythic | 5 → 8; passo 0.25 | 5 | 6.5 | 8 | 11 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

[EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java#L66-L68) registra GENERIC_MAX_HEALTH (Mojang Attributes.MAX_HEALTH) com default 20, faixa [1,1024], sincronizável. [LivingEntity](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java#L1121-L1165) lê o atributo em getMaxHealth(): float (L1817–1819), e setHealth(float): void limita a vida corrente a [0,vida máxima]. refreshDirtyAttributes(): void / Yarn updateAttributes percorre os atributos pendentes, onAttributeUpdated(Holder<Attribute>): void / Yarn updateAttribute reduz a vida corrente se excede o novo máximo. O tick também chama essa atualização (L2563). Para jogadores, elevar o máximo não executa heal nem preenche automaticamente a diferença: 12/20 → 12/28; remover bônus com vida 25 reduz a vida a 20. **Exceção material comprovada:** [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/LivingEntityMixin.java) (blob 015a97beb28b7afc34d3afb2680d1a94f351b493) em detectEquipmentUpdates HEAD registra p=vida/máximo se não-Player e ambos positivos; TAIL chama setHealth(novo máximo×p) e limpa campo. Exemplo não-Player 12/20 → 16,8/28; remoção de 25/28 → 17,86/20. Não passa por heal/LivingHealEvent, não atribui owner; só nessa rota de equipamentos, não toda mudança de atributo. A cura efetiva continua sob a autoridade do host; [patch LivingEntity NeoForge](https://github.com/neoforged/NeoForge/blob/d8d64b44bb46323d44520fe27feda0a9a08c1c82/patches/net/minecraft/world/entity/LivingEntity.java.patch#L152-L160) encaminha heal pelo evento e retorna para quantidade ≤0. Não tratar o aumento do teto como cura ou absorção. Perks podem compor o atributo com identidade própria, sem duplicar a atualização de vida.

Consumidores vanilla analisados em espelho de descompilação Yarn 1.21.1 fixado por commit e confrontados com mappings 1.21.1, documentação Mojang e patches oficiais NeoForge 21.1.248; não é fonte publicada pela Mojang nem prova de equivalência ao JAR físico. Ver dossiê compartilhado.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
