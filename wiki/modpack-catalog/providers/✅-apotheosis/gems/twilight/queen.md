# Queen — gema

**⚠️ Contrato técnico parcial — fonte da versão exata; lacuna funcional explicitada** · Apotheosis 8.8.0

## Identidade e proveniência

Gema condicional Twilight Forest: fortificação, dano de frio, aumento de loot sob dano de frio acumulado e aplicação de Frosted a alvo de flecha.

Registry dinâmico gems; ID `apotheosis:twilight/queen`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/twilight/queen.json), Git blob SHA-1 `f646a64d349249760a40b29bd172151950c9afb6`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `flawed`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `twilightforest:twilight_forest`; pesos explicitamente definidos: summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: neoforge:mod_loaded:twilightforest. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| apotheosis:chestplate | [twilight_fortification](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/compat/twilight/FortificationBonus.java) | — | — | chance=0.05; cooldown=6000 | chance=0.1; cooldown=5400 | chance=0.125; cooldown=5100 | chance=0.15; cooldown=4800 |
| apotheosis:helmet | [attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) / apothic_attributes:cold_damage / add_multiplied_total | — | — | 0.5 | 0.625 | 0.75 | 0.9 |
| apotheosis:melee_weapon | [frozen_drops](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/special/FrozenDropsBonus.java) | — | — | — | 0.666 | 1.35 | 2.25 |
| apotheosis:bow, apotheosis:trident | [mob_effect](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) / twilightforest:frosted / arrow_target | — | — | — | — | duration=180; amplifier=1; cooldown=500 | duration=240; amplifier=2; cooldown=500 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável.

## Efeitos e cadeia causal

FortificationBonus.doPostHurt(GemInstance,LivingEntity,DamageSource):void verifica CD, presença do attachment TFDataAttachments.FORTIFICATION_SHIELDS e nextFloat<=chance; solicita setShields(user,5,true), som e CD; comportamento dos escudos pertence à dependência. FrozenDropsBonus.modifyLoot(GemInstance,ObjectArrayList<ItemStack>,LootContext):void requer THIS_ENTITY Mob e DIRECT_ATTACKING_ENTITY ServerPlayer; compara COLD_DAMAGE_TAKEN/maxHealth>=0.55. Para cada stack não CANNOT_BE_DUPLICATED, calcula extra=count*p, truncamento e sorteio da parte fracionária se >0.001; preenche stack até max e insere cópias até consumir extra. AffixHookLootModifier usa TOOL primeiro, senão arma do atacante direto; gemas antes de afixos. MobEffectBonus.onProjectileImpact para ARROW_TARGET requer AbstractArrow e ENTITY LivingEntity; usa snapshot de arma, CD por receptor; aplicação antes de dano confirmado. Cold_damage é modificador do atributo, não afirmação de todos os danos de gelo. Modlist não fornece linha Twilight Forest identificável.

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

### Contador de frio

[AdventureEvents.recordColdDamage(LivingDamageEvent.Post):void](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) (a932667f501bca3827cf58e25b01936e66f60093) exige ID exato ALObjects.DamageTypes.COLD_DAMAGE, soma e.getNewDamage() ao attachment do receptor. Não usa tag genérica nem exige mesmo autor de todo frio acumulado. [Apoth.Attachments.COLD_DAMAGE_TAKEN](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) (7a26c869e82ba1376746dffa7c5a4822d19fd3f2) default 0F, serialize(Codec.FLOAT), sem reset por tick nesse produtor. FrozenDropsBonus compara com maxHealth vivo. Apoth.java declara TagKey apotheosis:cannot_be_duplicated; composição efetiva não recuperada no caminho tentado.

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.

**Pendência de nível 2:** Faltam versão/artefato Twilight Forest, consumidor de escudos e Frosted e conteúdo da tag cannot_be_duplicated. Produtor e serialização do frio comprovados.

## Complemento de evidência — 07/12/2026

Fonte 8.8.0 e 8.9.0: JSON Queen f646a64d349249760a40b29bd172151950c9afb6 e FrozenDropsBonus.java df11573184498b9704809f89ac1c8f35b3976ba3 iguais. Tag stock recuperada (98b6e41b88c031c29ac333b75381932e237a4f41): replace=false, valor opcional occultism:soul_shattered. Composição efetiva externa não verificada. Limiar real >=0.55 do corpo, não 75% do comentário. Resolve a lacuna de conteúdo stock da tag, não o contrato completo de Twilight. A seção de pendência histórica acima fica atualizada apenas nesse ponto. Escudos e Frosted ainda dependem de versão/presença e consumidor externo comprovados; manter ⚠️. [Dossiê](../../EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md).

## Complemento causal — post-hurt e referência externa condicionada

O dispatcher nativo de FortificationBonus é TAIL de EnchantmentHelper.doPostAttackEffectsWithItemSource, no ramo de target LivingEntity e slots vivos deste receptor, com GemInstance válida; usa cooldown por receptor e ID derivado de gema/grupo/socket. O corpo do bônus e dispatcher são idênticos entre 8.8.0 e 8.9.0. Só solicita setShields(user,5,true) se o attachment já existe e o roll passar; não cria attachment por si. Fonte Twilight candidata `20fc3ea9a3b2dd65a949fb7637d06607bc956119` mostra que setShields temporário substitui o contador e reseta timer=240, e a proteção cancela LivingIncomingDamageEvent sem BYPASSES_ARMOR consumindo um escudo. Frosted candidato aplica modificador de velocidade base -0.15 total e atualiza congelamento a cada tick com cap required. Não atribuir essas regras a uma release instalada sem vínculo comprovado. [Dossiê com métodos, blobs, persistência, gates e limites](../../EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md). Continuam parciais a versão/identidade da dependência e o consumidor efetivamente aplicável. NO_MUTATION.

## Aplicabilidade na composição declarada

Condição stock idêntica em 8.8.0 e 8.9.0: neoforge:mod_loaded twilightforest; o loader Placebo/NeoForge avalia antes da desserialização/registro. Modlist 4b358bedd83b987235e887a6c39a3ea44ba33834 não declara Twilight Forest. Logo, se a composição carregada e o recurso stock corresponderem à lista, esta ficha descreve um perfil inativo. Ver [prova causal do gate](../../EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md#prova-estática-do-gate-de-carregamento-880-e-890). O ramo ativo não é certificado sem versão do host; nenhuma alteração de status/ledger.
