# Endersurge — gema

**✅ Contrato técnico estático — fonte da versão exata, sem nova paridade binária comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

[JSON stock da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/gems/the_end/endersurge.json), blob Git `a9693493623b6c2c977af0b40606b0dc04176af1`, idêntico ao histórico. JAR físico previamente observado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. EnchantmentBonus GLOBAL opera nas entradas positivas da consulta de encantamentos e preserva a fronteira do evento host; não concede encantamentos ausentes nem altera universalmente todas as fórmulas de dano. O limite de consulta permanece 255. [Dossiê diferencial](../../GEMS-DIMENSIONAL-RARITIES-8.9.0.md). Os parâmetros e a cadeia abaixo são a prova histórica reutilizada, sujeita às ressalvas atuais acima; não constituem nova leitura binária. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Aumenta os níveis efetivos de todos os encantamentos já presentes no mapa da consulta do item socketado.

Registry dinâmico gems; ID `apotheosis:the_end/endersurge`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_end/endersurge.json), Git blob SHA-1 `a9693493623b6c2c977af0b40606b0dc04176af1`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `flawless`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `minecraft:the_end`; pesos explicitamente definidos: summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: nenhuma no JSON stock. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| {"type":"neoforge:any"} | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / minecraft:sharpness / global | — | — | — | — | 1 | 2 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável.

## Efeitos e cadeia causal

EnchantmentBonus.getEnchantmentLevels(GemInstance,GetEnchantmentLevelEvent):void no modo GLOBAL percorre keySet do mapa mutável, e para cada encantamento com nível n>0 solicita upgrade(n+v). O campo enchantment=sharpness é obrigatório no codec, mas não restringe o ramo GLOBAL. GemClass EXPLICIT_CODEC usa HolderSet de LootCategory (neoforge:any); Gem.isValidIn ainda rejeita NONE e exige categoria/pureza suportadas. AdventureEvents.enchLevels HIGH guarda reentrância, processa gemas antes de afixos; SocketedGems.streamValidGems e GemInstance.getEnchantmentLevels limitam despacho a instância válida. Mapa temporário/upgrade conserva máximo e clamp 255, conforme [Prosperous](../../affixes/breaker/enchantment/prosperous.md). Não cria novos encantamentos, não altera nível salvo, nem limita o bônus a Sharpness. Cada consumidor nativo do encantamento utiliza seu nível efetivo e fórmula específica; não há dano, alcance, cura, custo, cooldown ou cast universal definido pela gema.

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.
