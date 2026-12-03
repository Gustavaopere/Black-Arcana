# Spectral

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/spectral; codec apotheosis:spectral; tipo ability; categorias apotheosis:bow, apotheosis:trident. Peso 25, qualidade 0.1; exclusive_set vazio. [spectral.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/spectral.json); blob Git SHA-1 `b976009fed09132eaf7220467c9911a79d541450`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

[SpectralShotAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/SpectralShotAffix.java) onProjectileFired(AffixInstance,LivingEntity,Projectile):void sorteio nextFloat<=chance; servidor e AbstractArrow. Cria flecha espectral via Items.SPECTRAL_ARROW.createArrow(level, defaultStack,user,inst.stack()), [SpectralArrowItem.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/item/SpectralArrowItem.java) cria SpectralArrowEntity com owner e arma. Chama shoot e depois copia deltaMovement/rotações atuais, crit, baseDamage e fire ticks da original; não copia indiscriminadamente todos componentes de projétil. pickup CREATIVE_ONLY, apoth.generated=true, addFreshEntity. Não consome segunda munição explicitamente. AdventureEvents.fireProjectile ignora generated, portanto não copia apoth.source_weapon por essa rota nem reexecuta afixos de disparo; arma nativa continua distinta. AA arrow join prioridade default, Apotheosis HIGH: original ainda não recebeu escala AA nessa cadeia; a nova flecha tem seu próprio gate AA e pode receber a escala uma vez. Sem cooldown ou garantia de spawn/acerto; novo projétil, não novo cast. [SpectralArrowEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/SpectralArrowEntity.java) onHit LivingEntity após hurt bem-sucedido aplica Glowing A=0 D=200 ticks por default, duration persistida NBT Duration; dano conforme AbstractArrow, não dano fixo adicional. Não promete reprodução em todos projéteis custom.

## Parâmetros e escalonamento

Chance de ativação por callback de projétil.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":0.2,"max":0.5} | 20% | 35% | 50% | 80% |
| mythic | {"min":0.3,"max":0.7} | 30% | 50% | 70% | 110% |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../RANGED-AFFIXES-8.8.0.md).
