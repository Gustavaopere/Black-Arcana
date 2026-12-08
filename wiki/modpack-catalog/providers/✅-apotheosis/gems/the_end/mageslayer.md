# Mageslayer — gema

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Usar a tabela 8.8.0, inclusive prot_shred 0.30/0.55/0.75 e armor_shred -0.20/-0.35/-0.55 em Normal/Flawless/Perfect; o cap 0.90 e os valores reduzidos referem-se à comparação 8.9.0/AA 2.11.0. [Reconciliação e consumidores](../../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova equivalência binária, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Troca parte da penetração de armadura por penetração de proteção em armas; no capacete converte fração do dano mágico recebido em solicitação de cura e redução; no escudo solicita Resistance.

Registry dinâmico gems; ID `apotheosis:the_end/mageslayer`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_end/mageslayer.json), Git blob SHA-1 `d510a9aca5c6c4c3c22a362293e52c2ac0051946`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `normal`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `minecraft:the_end`; pesos explicitamente definidos: summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: nenhuma no JSON stock. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| apotheosis:melee_weapon, apotheosis:trident | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:prot_shred / add_value | — | — | — | 0.3 | 0.55 | 0.75 |
| apotheosis:melee_weapon, apotheosis:trident | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:armor_shred / add_multiplied_base | — | — | — | -0.2 | -0.35 | -0.55 |
| apotheosis:helmet | [mageslayer](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/special/MageSlayerBonus.java) | — | — | — | 0.15 | 0.225 | 0.35 |
| apotheosis:shield | [mob_effect](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) / minecraft:resistance / block_self | — | — | — | duration=200; amplifier=0; cooldown=400 | duration=300; amplifier=0; cooldown=400 | duration=300; amplifier=1; cooldown=400 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável.

## Efeitos e cadeia causal

MultiAttrBonus aplica prot_shred e armor_shred ao grupo de slots; mitigação segundo [dossiê melee](../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md). MageSlayerBonus.onHurt(GemInstance,DamageSource,LivingEntity,float):float testa apenas Tags.DamageTypes.IS_MAGIC; solicita user.heal(D*r) e devolve D*(1-r). Ao contrário de DamageReductionBonus, não testa localmente BYPASSES_INVULNERABILITY/BYPASSES_ENCHANTMENTS. AdventureEvents.onDamage LOW passa valor corrente por slots, gemas antes de afixos; cura efetivamente aceita depende de saúde disponível/eventos/atributos, e o restante passa por mitigação posterior. MobEffectBonus.onShieldBlock usa BLOCK_SELF e solicita Resistance ao usuário, sem testar getBlocked; retorna amount inalterado. A aplicação é condicionada a CD do receptor por makeUniqueId; inicia CD mesmo sem confirmar sucesso de addEffect, stacking false. Resistance A=0/1 reduz nominalmente 20/40% no estágio de efeitos após armadura, sujeito a tags e Sundering conforme [Reinforcing](../../affixes/shield/mob_effect/reinforcing.md). Não é reflexão de dano nem imunidade universal.

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.

## Histórico comparativo — contrato 8.9.0

A seção acima é o contrato ativo (8.8.0). Em 8.9.0, substituem-se exclusivamente os valores das duas primeiras linhas de parâmetros: prot_shred ADD_VALUE Normal/Flawless/Perfect = 0.25/0.35/0.45; armor_shred ADD_MULTIPLIED_BASE = -0.15/-0.30/-0.50. AA 2.11.0 limita PROT_SHRED a 0.90. Capacete, escudo, pesos, pureza mínima e unique permanecem; ver [comparação de fontes, blobs e consumidores](../../GEMS-LUNAR-MAGESLAYER-8.9.0.md). Fonte `7dd7cec26830074f1745529eb8f1f533092733d0`, SHA-1 release `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; NO_MUTATION / NOT_TESTED; sem nova paridade binária.
