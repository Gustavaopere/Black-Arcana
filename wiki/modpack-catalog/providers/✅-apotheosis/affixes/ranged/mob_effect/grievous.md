# Grievous

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/grievous; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow, apotheosis:trident. Efeito/encantamento apothic_attributes:grievous. Peso 25, qualidade 0.1; exclusive_set vazio. [grievous.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/grievous.json); blob Git SHA-1 `e33ee504c4e4313ff2f385b4201ad0d3f546f5df`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking false. [GrievousEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/GrievousEffect.java) HEALING_RECEIVED ADD_VALUE -0.4*(A+1), ID grievous_wounds; base 1 clamp [0,1000]. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) heal(LivingHealEvent) HIGH multiplica amount pelo atributo efetivo, cancela se resultado <=0. Isoladamente A=0 → 60% da cura, A=1→20%, A>=2→0; outros modificadores podem mudar. Não reduz maxHP nem absorção diretamente, não causa dano por si só; não cobre setHealth direto sem evento.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":200,"amplifier":0,"cooldown":500} | 200/0/500 | 200/0/500 | 200/0/500 | 200/0/500 |
| rare | {"duration":{"min":200,"max":300,"step":20},"amplifier":0,"cooldown":500} | 200/0/500 | 260/0/500 | 300/0/500 | 400/0/500 |
| epic | {"duration":{"min":200,"max":300,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":400} | 200/0/400 | 260/0/400 | 300/1/400 | 400/2/400 |
| mythic | {"duration":{"min":200,"max":300,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":400} | 200/0/400 | 260/1/400 | 300/2/400 | 400/4/400 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
