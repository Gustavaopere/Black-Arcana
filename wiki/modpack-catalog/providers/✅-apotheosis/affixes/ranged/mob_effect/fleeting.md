# Fleeting

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/fleeting; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow, apotheosis:trident. Efeito/encantamento minecraft:speed. Peso 25, qualidade 0.1; exclusive_set vazio. [fleeting.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/fleeting.json); blob Git SHA-1 `cb7da42dc35a1eec0e98236bf9cba9c0bd1b0d72`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_SELF exige impacto ENTITY contra LivingEntity e owner atual LivingEntity, aplica ao owner, não à vítima e não no momento do disparo. CD ausente=0, sem consulta/registro de tracker; stacking false. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL 0.2F*(A+1); mesma identidade/modificador de Speed de Elusive/Nimble, merge nativo. A=0/1/2 → +20/+40/+60%; não é multiplicador de velocidade da flecha.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":100,"max":200,"step":20},"amplifier":0} | 100/0/0 | 160/0/0 | 200/0/0 | 300/0/0 |
| rare | {"duration":{"min":100,"max":200,"step":20},"amplifier":0} | 100/0/0 | 160/0/0 | 200/0/0 | 300/0/0 |
| epic | {"duration":{"min":100,"max":200,"step":20},"amplifier":{"min":0,"max":1,"step":0.25}} | 100/0/0 | 160/0/0 | 200/1/0 | 300/2/0 |
| mythic | {"duration":{"min":100,"max":300,"step":20},"amplifier":{"min":0,"max":2,"step":0.25}} | 100/0/0 | 200/1/0 | 300/2/0 | 500/4/0 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
