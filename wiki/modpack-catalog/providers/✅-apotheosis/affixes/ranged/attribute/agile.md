# Agile

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/attribute/agile, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/ranged/attribute/agile.json; SHA-256 atual 7691a289340eaf8de52c8511e1b0f07f2a81313f41e71b8eb0a4b44cb1836a88, histórico 7691a289340eaf8de52c8511e1b0f07f2a81313f41e71b8eb0a4b44cb1836a88; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:draw_speed", "categories": ["apotheosis:bow"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.4, "min": 0.2}, "apotheosis:epic": {"max": 0.6, "min": 0.5}, "apotheosis:mythic": {"max": 0.65, "min": 0.5}, "apotheosis:rare": {"max": 0.5, "min": 0.3}, "apotheosis:uncommon": {"max": 0.4, "min": 0.2}}}.

DRAW_SPEED, PercentageAttribute base1 [0,4] sync, ADD_MULTIPLIED_TOTAL, bow (grupo HAND, inclui crossbow). AttributeEvents.drawSpeed(LivingEntityUseItemEvent.Tick), prioridade padrão: apenas Player, item ProjectileWeaponItem ou TridentItem, t=atributo efetivo-1, retorna se t=0. Sem gate explícito de lado. Usa offset -1 se t>0 e +1 se t<0 (depois t=abs(t)). Enquanto t>1 modifica duração restante por offset e subtrai1; se t>.5, modifica em tickCount par e subtrai .5; depois n=(int)floor(1/min(1,t)), modifica se tickCount%n=0. Comparações estritas, fase global da entidade e quantização, não divisão contínua exata. Ex.: atributo1.4 nominal, t=.4, n=2, avança 1 tick adicional a cada dois ticks (além do decremento host), não exatamente 40% de aceleração. Host onItemUseTick retorna -1 se cancelado, senão duração, updateUsingItem grava antes de onUseTick e decrementa 1. BowItem.releaseUsing usa u=getUseDuration-restante ajustado por EventHooks.onArrowLoose (negativo cancela), p=min(1,((u/20)^2+2u/20)/3) em float, exige munição e p>=.1, servidor shoot se lista não vazia, velocidade solicitada 3p, crit flag p=1. Crossbow charge=floor(20*modifyCrossbowChargingTime(stack,user,1.25F)), power=min(1,u/charge); release carrega se power>=1, não carregado e tryLoadProjectiles true. TridentItem exige u>=10, gate durabilidade/Riptide e clima, ramo sem spin cria ThrownTrident e shootFromRotation 2.5; não usar fórmula de arco para todos. Afixo não é redução direta de cooldown/mana, não altera custo próprio, munição, desgaste ou targeting. Pode afetar uso elegível distinto do item que fornece atributo; outros mods podem ter rota própria.

Produtores, consumidores, condições, fórmulas, atribuição, persistência e limites no [dossiê físico](../../../EVIDENCE-8.9.0-RANGED-ATTRIBUTES-LOOTING.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast, mana ou cooldown próprios; custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/attribute/agile; codec apotheosis:attribute; tipo stat; categorias apotheosis:bow. Atributo apothic_attributes:draw_speed; ADD_MULTIPLIED_TOTAL. Peso 25, qualidade 0.1; exclusive_set vazio. [agile.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/attribute/agile.json); blob Git SHA-1 `1fb24d8c82d5b8072d21065709cf67cb48f66cae`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível, grupo de slot por categoria e modificador por ID conforme dossiê. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) drawSpeed(LivingEntityUseItemEvent.Tick):void apenas Player e item ProjectileWeaponItem ou TridentItem. DRAW_SPEED base 1, clamp [0,4]. t=atributo-1; offset=-1 se positivo, +1 se negativo (t passa absoluto). Enquanto t>1, altera duração restante pelo offset e subtrai 1; se t>0.5, altera em ticks pares e subtrai 0.5; então mod=floor(1/min(1,t)), altera se tickCount%mod==0. Não é divisão contínua exata do tempo de carga: depende de fase e quantização. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) usa duração do evento antes do tick do item e decremento normal; cancelamento retorna -1. [BowItem.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/item/BowItem.java) usa u=maxUseTime-restante, p=min(1,((u/20)^2+2*(u/20))/3), dispara se p>=0.1 e munição disponível, velocidade inicial 3p, crítico se p=1. Carga normal 20 ticks virtuais. BOW inclui crossbow; efeito no contador não implica mesma fórmula de arco para toda arma. Sem custo próprio além do uso nativo.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.2,"max":0.4} | 0.2 | 0.3 | 0.4 | 0.6 |
| uncommon | {"min":0.2,"max":0.4} | 0.2 | 0.3 | 0.4 | 0.6 |
| rare | {"min":0.3,"max":0.5} | 0.3 | 0.4 | 0.5 | 0.7 |
| epic | {"min":0.5,"max":0.6} | 0.5 | 0.55 | 0.6 | 0.7 |
| mythic | {"min":0.5,"max":0.65} | 0.5 | 0.58 | 0.65 | 0.8 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
