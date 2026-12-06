# Shulkers

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/shulkers; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow. Efeito/encantamento minecraft:levitation. Peso 25, qualidade 0.1; exclusive_set vazio. [shulkers.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/shulkers.json); blob Git SHA-1 `3f4990e4e1b9bd6f91c80f9d5a070ba6f0e9d69d`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking false. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) travel em ramo normal, q=vy+0.2*(0.05*(A+1)-vy), substitui gravidade nesse ramo; aplica drag vertical 0.98F quando apropriado (Flutterer usa fricção); noDrag preserva q. tickMovement chama onLanding durante Levitation, tickFallFlying condiciona voo à ausência do efeito. Não é teleporte, altura fixa, velocidade terminal universal nem dano direto; queda posterior e colisão são host.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"duration":{"min":20,"max":80,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":140} | 20/0/140 | 60/0/140 | 80/1/140 | 140/2/140 |
| mythic | {"duration":{"min":20,"max":100,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":140} | 20/0/140 | 60/1/140 | 100/2/140 | 180/4/140 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
