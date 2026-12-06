# Streamlined

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/attribute/streamlined, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/ranged/attribute/streamlined.json; SHA-256 atual a9098aa1814b3340b56721ee3d7d6bbf49fb711d6c82502cc6c0dc7f18f0cb42, histórico a9098aa1814b3340b56721ee3d7d6bbf49fb711d6c82502cc6c0dc7f18f0cb42; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:arrow_velocity", "categories": ["apotheosis:bow", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.2, "min": 0.15}, "apotheosis:epic": {"max": 0.3, "min": 0.15}, "apotheosis:mythic": {"max": 0.35, "min": 0.15}, "apotheosis:rare": {"max": 0.25, "min": 0.15}, "apotheosis:uncommon": {"max": 0.2, "min": 0.15}}}.

ARROW_VELOCITY, PercentageAttribute base1 [0,10] sync, ADD_MULTIPLIED_TOTAL, bow HAND/trident MAINHAND. Mesmo join/marker de Elven; owner LivingEntity -> setDeltaMovement(deltaMovement.scale(atributo efetivo)), vetor completo, sem mudar orientação de mira ou owner. Snapshot de valor aplicado no join, não multiplicador continuamente reavaliado. AbstractArrow.tick em voo aplica inércia .99F ou getWaterInertia (.6F; ThrownTrident override .99F) e applyGravity quando ramo noPhysics falso, getDefaultGravity=.05; colisões, retorno de tridente e outras mutações nativas continuam. Velocidade no impacto entra em B de AbstractArrow, por isso pode modificar dano de flecha além de trajetória; tridente tem cálculo independente 8 HP. Ex.: baseDamage=2, velocidade de impacto hipotética 3, ARROW_DAMAGE=1.4 e ARROW_VELOCITY=1.35 aplicados ao vetor sem perdas intermediárias, B=ceil(11.34)=12 sem encantamento/crítico; não previsão de alcance/HP real. Sem nova entidade, área, mana ou cooldown próprio.

Produtores, consumidores, condições, fórmulas, atribuição, persistência e limites no [dossiê físico](../../../EVIDENCE-8.9.0-RANGED-ATTRIBUTES-LOOTING.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast, mana ou cooldown próprios; custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/attribute/streamlined; codec apotheosis:attribute; tipo stat; categorias apotheosis:bow, apotheosis:trident. Atributo apothic_attributes:arrow_velocity; ADD_MULTIPLIED_TOTAL. Peso 25, qualidade 0.1; exclusive_set vazio. [streamlined.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/attribute/streamlined.json); blob Git SHA-1 `0fbb4a4c9bdf24665aeb852da0a684c0ee32da0c`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível, grupo de slot por categoria e modificador por ID conforme dossiê. Multiplica atributo ARROW_VELOCITY por (1+m). [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) arrow(EntityJoinLevelEvent):void exige AbstractArrow, servidor e ausência do marcador apothic_attributes.arrow.done; se owner LivingEntity, multiplica baseDamage pelo atributo ARROW_DAMAGE e deltaMovement por ARROW_VELOCITY; grava marker true mesmo sem owner living. Ambos base 1, clamp [0,10], [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java). Leitura no join, não no impacto, valores persistidos em damage/Motion e marker NeoForgeData. [PersistentProjectileEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/PersistentProjectileEntity.java) onEntityHit usa ceil(clamp(norm(v_impacto)*d_enc,0,2147483647)), com d_enc após enchantment damage, e crítico nativo adicional; mitigação e projDmg de AA (PROJECTILE_DAMAGE do owner no LivingIncomingDamageEvent HIGHEST) são etapas distintas. [TridentEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/TridentEntity.java) override usa 8 HP antes de enchantments, não baseDamage*velocidade; portanto elegibilidade do tridente não prova aumento de seu dano pelo caminho de flecha. Multiplica vetor inicial completo, sem nova mira ou alvo. Trajetória, gravidade, drag e colisão do host continuam; não promete alcance linear nem mesma magnitude de dano em todos impactos.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.15,"max":0.2} | 0.15 | 0.18 | 0.2 | 0.25 |
| uncommon | {"min":0.15,"max":0.2} | 0.15 | 0.18 | 0.2 | 0.25 |
| rare | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| epic | {"min":0.15,"max":0.3} | 0.15 | 0.23 | 0.3 | 0.45 |
| mythic | {"min":0.15,"max":0.35} | 0.15 | 0.25 | 0.35 | 0.55 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
