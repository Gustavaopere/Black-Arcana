# Streamlined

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
