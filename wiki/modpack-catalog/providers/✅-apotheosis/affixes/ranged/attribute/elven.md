# Elven

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/attribute/elven, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/ranged/attribute/elven.json; SHA-256 atual bf49e501f6e256806887d611501af02f82dd8a973258e2126ca83219b5b2a7af, histórico bf49e501f6e256806887d611501af02f82dd8a973258e2126ca83219b5b2a7af; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:arrow_damage", "categories": ["apotheosis:bow", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.2, "min": 0.15}, "apotheosis:epic": {"max": 0.35, "min": 0.25}, "apotheosis:mythic": {"max": 0.4, "min": 0.25}, "apotheosis:rare": {"max": 0.3, "min": 0.2}, "apotheosis:uncommon": {"max": 0.25, "min": 0.15}}}.

ARROW_DAMAGE, PercentageAttribute base1 [0,10] sync, ADD_MULTIPLIED_TOTAL, bow HAND/trident MAINHAND. AttributeEvents.arrow(EntityJoinLevelEvent) prioridade padrão: AbstractArrow servidor sem persistentData apothic_attributes.arrow.done, owner LivingEntity -> baseDamage*=atributo efetivo ARROW_DAMAGE; também velocity conforme Streamlined; marca true mesmo sem owner LivingEntity. Não é nova leitura no impacto e não exige que arma usada seja a stack que fornece atributo. AbstractArrow.onHitEntity: v=float(norm(deltaMovement)), d=baseDamage (modificado por EnchantmentHelper.modifyDamage em ServerLevel com arma não nula); B=ceil(clamp(v*d,0,2147483647)), crítico nativo se flag soma nextInt(floor(B/2)+2), saturando em MAX_INT. Dano solicitado hurt, não HP final. ThrownTrident.onHitEntity override usa 8 HP antes de encantamentos, sem consumir baseDamage*velocidade; não prometer aumento de dano de tridente por Elven. Marker persistente e dados nativos no dossiê; PROJECTILE_DAMAGE do responsável no Incoming é rota independente e viva. Não cria projétil, dano tipo novo, AOE ou cooldown.

Produtores, consumidores, condições, fórmulas, atribuição, persistência e limites no [dossiê físico](../../../EVIDENCE-8.9.0-RANGED-ATTRIBUTES-LOOTING.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Sem cast, mana ou cooldown próprios; custos nativos permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/attribute/elven; codec apotheosis:attribute; tipo stat; categorias apotheosis:bow, apotheosis:trident. Atributo apothic_attributes:arrow_damage; ADD_MULTIPLIED_TOTAL. Peso 25, qualidade 0.1; exclusive_set vazio. [elven.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/attribute/elven.json); blob Git SHA-1 `eba4645c862769532e50c494edb97be0498bc681`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível, grupo de slot por categoria e modificador por ID conforme dossiê. Multiplica atributo ARROW_DAMAGE do portador por (1+m), onde m é valor de afixo. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) arrow(EntityJoinLevelEvent):void exige AbstractArrow, servidor e ausência do marcador apothic_attributes.arrow.done; se owner LivingEntity, multiplica baseDamage pelo atributo ARROW_DAMAGE e deltaMovement por ARROW_VELOCITY; grava marker true mesmo sem owner living. Ambos base 1, clamp [0,10], [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java). Leitura no join, não no impacto, valores persistidos em damage/Motion e marker NeoForgeData. [PersistentProjectileEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/PersistentProjectileEntity.java) onEntityHit usa ceil(clamp(norm(v_impacto)*d_enc,0,2147483647)), com d_enc após enchantment damage, e crítico nativo adicional; mitigação e projDmg de AA (PROJECTILE_DAMAGE do owner no LivingIncomingDamageEvent HIGHEST) são etapas distintas. [TridentEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/TridentEntity.java) override usa 8 HP antes de enchantments, não baseDamage*velocidade; portanto elegibilidade do tridente não prova aumento de seu dano pelo caminho de flecha. Não multiplica automaticamente dano de todo projétil ou dano mágico.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.15,"max":0.2} | 0.15 | 0.18 | 0.2 | 0.25 |
| uncommon | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| rare | {"min":0.2,"max":0.3} | 0.2 | 0.25 | 0.3 | 0.4 |
| epic | {"min":0.25,"max":0.35} | 0.25 | 0.3 | 0.35 | 0.45 |
| mythic | {"min":0.25,"max":0.4} | 0.25 | 0.33 | 0.4 | 0.55 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
