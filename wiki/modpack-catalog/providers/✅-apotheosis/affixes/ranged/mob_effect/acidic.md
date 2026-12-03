# Acidic

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/acidic; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow. Efeito/encantamento apothic_attributes:sundering. Peso Pinnacle 20, qualidade 0.75; exclusive_set vazio. [acidic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/acidic.json); blob Git SHA-1 `3009e45ff07c1e8f6210739c71ad02ff774b7d6a`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking true cap 4. Mesmo consumer comprovado em [Caustic](../../melee/mob_effect/caustic.md): [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java) adiciona D*0.2*(A+1) ao valor bruto de resistência, com A zero-based, D após armor; ramo exige ausência de bypass efeitos/resistência. Atualização do damage container e mitigação posteriores conforme dossiê Melee. Não confundir com dano direto ou amplificação universal. Peso apenas Pinnacle 20, qualidade 0.75.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| mythic | {"duration":{"min":80,"max":160,"step":20},"amplifier":0,"cooldown":40} | 80/0/40 | 120/0/40 | 160/0/40 | 240/0/40 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
