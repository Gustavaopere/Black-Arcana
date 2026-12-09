# Spectral

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte da release pinada e identidade binária SHA-exata previamente observada.**

## Atualização da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/spectral, codec apotheosis:spectral. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0 e Placebo 9.9.4 físicos previamente observados. [Recurso stock na release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/affixes/ranged/spectral.json), blob b976009fed09132eaf7220467c9911a79d541450, SHA-256 bfc47963f47796f23e83bc1e85ce742c5fb4e9af718efc042617192d245f81d5 recomputado nesta sessão sobre o arquivo da fonte atual, idêntico aos membros físicos 8.8.0/8.9.0 anteriormente registrados.

SpectralShotAffix.onProjectileFired(AffixInstance,LivingEntity,Projectile):void, nextFloat<=chance antes de gate servidor/AbstractArrow. Epic .2–.5, Mythic .3–.7, default step .01, L2 .8/1.1 sem cap próprio. Cria Items.SPECTRAL_ARROW.createArrow(level,defaultStack,user,inst.stack()), chama shoot(XRot,YRot,0,2,1), sobrescreve deltaMovement com original e XRot/YRot atuais, crit flag, baseDamage, remainingFireTicks. cloneMotion autoatribui dest.yRotO e dest.xRotO, não copia rotações anteriores, posição ou NBT integral. pickup CREATIVE_ONLY, apoth.generated=true, addFreshEntity, retorno ignorado. Owner user, arma nativa associada pela factory, sem segundo consumo explícito de munição/cast/CD próprio. fireProjectile ignora generated, sem snapshot apoth.source_weapon por essa rota nem recursão própria. AA arrow join default e marcador separado podem escalar nova flecha uma vez; não garantir paridade de dano com original. Host SpectralArrowEntity.onHit após dano aceito solicita Glowing A0 D200 default, getEffectCause; NBT Duration, imunidade/merge aplicáveis. Não garante spawn/acerto.

AdventureEvents.fireProjectile(EntityJoinLevelEvent) HIGH: Projectile sem apoth.generated, owner LivingEntity, seleciona getUseItem; se vazio mainhand, se vazia/não ranged offhand, se vazia retorna. Não comprova arma usada por todo projétil custom; sem gate explícito servidor/loadedFromDisk no dispatch. Gemas antes de streamAffixes(weapon).onProjectileFired; depois AffixHelper.copyToProjectile(ItemStack,Entity) serializa stack inteira em apoth.source_weapon se afixos/gemas presentes. getSourceWeapon(Entity):ItemStack parseOptional com registryAccess; getAffixes(Projectile) revalida stack/holder/categoria/raridade e lê nível. NeoForgeData persiste, sem garantia de snapshot imutável após novo join. AdventureEvents.impact(ProjectileImpactEvent) prioridade padrão, gemas antes de afixos; AffixInstance.onProjectileImpact(Projectile,HitResult,HitResult.Type) delega nível/raridade/resultado. Patch AbstractArrow.tick chama EventHooks.onProjectileImpact antes de hitTargetOrDeflectSelf; cancelamento retorna true e break. Impacto não implica hurt aceito. Sem gate de lado no dispatch; aplicação do status verifica servidor.

Nível L inicial nextFloat, persistido [0,2]; StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; getInt trunca. Tabelas históricas de D/A/CD e raridade aplicáveis por igualdade byte-exata do recurso; L=2 extrapolação, não rolagem normal. Custos nativos de ataque/munição permanecem. Dossiê [fonte correspondente e evidências](../../EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md), [delta físico](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem QA física, sem nova leitura dos corpos binários específicos nesta sessão, sem garantia de paridade fonte/JAR completa. Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, não SHA_EXACT_BINARY_BEHAVIOR. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual. Referências de host são espelho Yarn pinado e patches NeoForge, não fonte oficial Mojang.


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
