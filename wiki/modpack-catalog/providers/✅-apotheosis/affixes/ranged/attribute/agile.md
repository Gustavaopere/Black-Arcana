# Agile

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
