# Magical

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte da release pinada e identidade binária SHA-exata previamente observada.**

## Atualização da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/magical, codec apotheosis:magical. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0 e Placebo 9.9.4 físicos previamente observados. [Recurso stock na release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/affixes/ranged/magical.json), blob 07fb58faf8bfb8db945cbe8fff839cce5eee76b5, SHA-256 a1b108941127abbc0b9509177127534f5eb6fbc1324cae41bd60f0ed6400e366 recomputado nesta sessão sobre o arquivo da fonte atual, idêntico aos membros físicos 8.8.0/8.9.0 anteriormente registrados.

MagicalArrowAffix.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent):void, AdventureEvents HIGH: exige directEntity AbstractArrow e instância válida MagicalArrowAffix no snapshot. Acrescenta IS_MAGIC e BYPASSES_ARMOR à fonte existente, sem mudar registry ID ou criar segundo dano. isRanged, Epic/Mythic, nível independente, sem RNG/CD próprios. DamageSourceMixin.is(TagKey) RETURN só força true para a própria tag adicionada, não expande tags compostas dinamicamente. AA isPhysicalDamage consulta IS_PHYSICAL e ausência de IS_NON_PHYSICAL; adicionar IS_MAGIC não implica que a consulta separada a IS_NON_PHYSICAL passe a true. Classificação física pode permanecer conforme tags originais/listeners. BYPASSES_ARMOR é consultada diretamente no cálculo de armadura; não anula proteção, resistência, absorção ou invulnerabilidade. EntityInvulnerabilityCheckEvent ocorre após cálculo vanilla de invulnerabilidade; não reexecuta checks anteriores. Owner, trajetória e magnitude nativos. Esta ressalva corrige inferência do texto histórico.

AdventureEvents.fireProjectile(EntityJoinLevelEvent) HIGH: Projectile sem apoth.generated, owner LivingEntity, seleciona getUseItem; se vazio mainhand, se vazia/não ranged offhand, se vazia retorna. Não comprova arma usada por todo projétil custom; sem gate explícito servidor/loadedFromDisk no dispatch. Gemas antes de streamAffixes(weapon).onProjectileFired; depois AffixHelper.copyToProjectile(ItemStack,Entity) serializa stack inteira em apoth.source_weapon se afixos/gemas presentes. getSourceWeapon(Entity):ItemStack parseOptional com registryAccess; getAffixes(Projectile) revalida stack/holder/categoria/raridade e lê nível. NeoForgeData persiste, sem garantia de snapshot imutável após novo join. AdventureEvents.impact(ProjectileImpactEvent) prioridade padrão, gemas antes de afixos; AffixInstance.onProjectileImpact(Projectile,HitResult,HitResult.Type) delega nível/raridade/resultado. Patch AbstractArrow.tick chama EventHooks.onProjectileImpact antes de hitTargetOrDeflectSelf; cancelamento retorna true e break. Impacto não implica hurt aceito. Sem gate de lado no dispatch; aplicação do status verifica servidor.

Nível L inicial nextFloat, persistido [0,2]; StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; getInt trunca. Tabelas históricas de D/A/CD e raridade aplicáveis por igualdade byte-exata do recurso; L=2 extrapolação, não rolagem normal. Custos nativos de ataque/munição permanecem. Dossiê [fonte correspondente e evidências](../../EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md), [delta físico](../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem QA física, sem nova leitura dos corpos binários específicos nesta sessão, sem garantia de paridade fonte/JAR completa. Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, não SHA_EXACT_BINARY_BEHAVIOR. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual. Referências de host são espelho Yarn pinado e patches NeoForge, não fonte oficial Mojang.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/magical; codec apotheosis:magical; tipo ability; categorias apotheosis:bow, apotheosis:trident. Peso 25, qualidade 0.1; exclusive_set vazio. [magical.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/magical.json); blob Git SHA-1 `07fb58faf8bfb8db945cbe8fff839cce5eee76b5`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

[MagicalArrowAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MagicalArrowAffix.java) canApplyTo categoria ranged e raridade Epic/Mythic; isLevelIndependent true. AdventureEvents.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent) HIGH exige directEntity AbstractArrow e ao menos um MagicalArrowAffix válido no snapshot apoth.source_weapon. Adiciona Tags.DamageTypes.IS_MAGIC e DamageTypeTags.BYPASSES_ARMOR à instância de DamageSource via [DamageSourceMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.java) is(TagKey) retorno; não substitui resource ID, nem cria segundo dano ou conjuração. [Entity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/Entity.java.patch) chama CommonHooks.isEntityInvulnerableTo após cálculo vanilla; tags novas não reexecutam checks anteriores automaticamente. Armor bypass afeta liquidação posterior, mas não implica bypass de proteção, resistência, absorção ou invulnerabilidade. AA isPhysicalDamage exclui neoforge:is_magic pelo tag is_non_physical stock, não garantir resultado de listeners externos. Sem multiplicador próprio, RNG ou cooldown; usa dano/owner/projétil nativo.

## Parâmetros e escalonamento

Elegibilidade por raridade, independente de nível.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | eligible | elegível | elegível | elegível | elegível |
| mythic | eligible | elegível | elegível | elegível | elegível |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../RANGED-AFFIXES-8.8.0.md).
