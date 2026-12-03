# Ensnaring

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/ensnaring; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow, apotheosis:trident. Efeito/encantamento minecraft:slowness. Peso 25, qualidade 0.1; exclusive_set vazio. [ensnaring.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/ensnaring.json); blob Git SHA-1 `d4b9eaa8db035391c098dfadf9a79d2a91829093`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking false. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL -0.15F*(A+1), mesmo ID effect.slowness; A=0/1/2 → -15/-30/-45% nesse estágio. Host clampa atributo, não garante imobilização, alcance fixo ou redução de projétil. Sem dano periódico.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":40,"max":80,"step":20},"amplifier":0,"cooldown":160} | 40/0/160 | 60/0/160 | 80/0/160 | 120/0/160 |
| rare | {"duration":{"min":40,"max":100,"step":20},"amplifier":0,"cooldown":160} | 40/0/160 | 80/0/160 | 100/0/160 | 160/0/160 |
| epic | {"duration":{"min":40,"max":120,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":160} | 40/0/160 | 80/0/160 | 120/1/160 | 200/2/160 |
| mythic | {"duration":{"min":80,"max":160,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":160} | 80/0/160 | 120/1/160 | 160/2/160 | 240/4/160 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
