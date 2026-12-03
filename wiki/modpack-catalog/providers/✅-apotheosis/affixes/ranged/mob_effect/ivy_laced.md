# Ivy Laced

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/ivy_laced; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow, apotheosis:trident. Efeito/encantamento minecraft:poison. Peso 25, qualidade 0.1; exclusive_set vazio. [ivy_laced.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/ivy_laced.json); blob Git SHA-1 `368e21e0e01364ecc61c00b833650dce32ba056c`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking true cap 5. [PoisonStatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/PoisonStatusEffect.java) intervalo I=25 >> A; se I<=0 todo tick, senão duração restante %I==0. Se HP>1 solicita 1 HP de magic() sem owner explícito; gate não garante piso absoluto de 1 HP sob amplificadores externos. Imunidades/merge/events do host permanecem. Dano periódico distinto de flecha, sem AOE/projétil próprio.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| rare | {"duration":{"min":100,"max":160,"step":20},"amplifier":0,"cooldown":40} | 100/0/40 | 140/0/40 | 160/0/40 | 220/0/40 |
| epic | {"duration":{"min":100,"max":160,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":40} | 100/0/40 | 140/0/40 | 160/1/40 | 220/2/40 |
| mythic | {"duration":{"min":100,"max":200,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":40} | 100/0/40 | 160/1/40 | 200/2/40 | 300/4/40 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
