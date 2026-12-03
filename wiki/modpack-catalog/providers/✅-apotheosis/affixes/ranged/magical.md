# Magical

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
