# Ironforged

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/ironforged, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual 030c4b6e686d6cc48e54d52ec286e904761037450f2538f83a5d16d8a13c9e60, histórico 030c4b6e686d6cc48e54d52ec286e904761037450f2538f83a5d16d8a13c9e60. JSON semanticamente igual ao histórico; valores e categorias da tabela histórica preservados. Atributo minecraft:generic.armor, operação add_value, categorias apotheosis:helmet, apotheosis:chestplate, apotheosis:leggings, apotheosis:boots. Raridades e magnitudes declaradas: {"apotheosis:common": {"max": 1.5, "min": 1.0, "step": 0.25}, "apotheosis:epic": {"max": 5.0, "min": 2.0, "step": 0.25}, "apotheosis:mythic": {"max": 8.0, "min": 4.0, "step": 0.25}, "apotheosis:rare": {"max": 3.0, "min": 1.5, "step": 0.25}, "apotheosis:uncommon": {"max": 1.5, "min": 1.0, "step": 0.25}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

ARMOR ADD_VALUE, base 0 e faixa host declarada [0,30], composição e rota do dano idênticas ao Adamantine para o atributo efetivo. getArmorValue floor, BYPASSES_ARMOR não usa etapa; AA 2.11.0 fornece fórmula de mitigação com shred/pierce e dano de armadura negativa. Afixo não é dano nem proteção percentual direta.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

**Limites globais:** os intervalos vanilla acima precedem a alteração de Apotheosis. O construtor das releases 8.8.0 e 8.9.0 solicita maxValue=200 para ARMOR e 100 para ARMOR_TOUGHNESS. Ver [contrato de limites](../../../mechanics/armor-attribute-caps.md); sem alegar execução física ou ausência de outros escritores.

## Registro histórico preservado — versão 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta armadura por valor aditivo; não implica redução de dano em pontos fixos.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/ironforged`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [ironforged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/ironforged.json), Git blob `d05e31a42efa6c4d9da19d29f589eb2184d3337a`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `minecraft:generic.armor`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`, `apotheosis:leggings`, `apotheosis:boots`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 1 → 1.5; passo 0.25 | 1 | 1.25 | 1.5 | 2 |
| uncommon | 1 → 1.5; passo 0.25 | 1 | 1.25 | 1.5 | 2 |
| rare | 1.5 → 3; passo 0.25 | 1.5 | 2.25 | 3 | 4.5 |
| epic | 2 → 5; passo 0.25 | 2 | 3.5 | 5 | 8 |
| mythic | 4 → 8; passo 0.25 | 4 | 6 | 8 | 12 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor final — contrato estático em fonte

O consumidor substituto do host é [CombatRulesMixin.getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float): float](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.java) → [ALCombatRules.getDamageAfterArmor(LivingEntity,DamageSource,float,float,float): float](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java). O dano D e a armadura/toughness efetivos são entradas, não valores brutos do afixo. Se src.getEntity() for LivingEntity, calcula a resistência a bypass R usando D, armadura inicial e toughness; shred >0,001 tem efetividade escalada por (1−R) e multiplica a armadura; depois pierce >0,001 é escalado por (1−R) e subtraído. Sem atacante LivingEntity não aplica esses dois bypasses. Se armadura residual A≤0, retorna D×(1+negativeArmorFactor×(−A)); fator default 0,015, faixa de configuração 0..1. Para A>0, a fórmula default retorna D×a/(a+A), com a=10 para D<20 e a=10+(D−20)/2 caso contrário. Com arma não nula e ServerLevel, o consumidor de encantamentos modifyArmorEffectiveness recebe 1−fator, resultado clamped [0,1] e reconvertido ao fator de dano. Fontes registram que dano que ignora armadura não segue essa rota. [ALConfig](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ALConfig.java) permite expressões próprias para a, armor e toughness; configuração física NÃO VERIFICADA. R default=min(toughness×0,02;0,6), expressão custom clamped [0,1]. Não duplicar esse cálculo em perks; dano final também pode sofrer outras etapas do pipeline.
O afixo usa ADD_VALUE, somando pontos de armadura antes do consumidor. Exemplo isolado: armadura 20 + 4 → 24, D=10 sem bypass: 100/34≈2,941 após armadura, contra 100/30≈3,333. Não equivale a subtrair 4 pontos do dano.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
