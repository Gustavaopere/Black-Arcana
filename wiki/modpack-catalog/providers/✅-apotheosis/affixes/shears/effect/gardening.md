# Gardening

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shears/effect/gardening`; codec `apotheosis:stoneforming`. Artefato e revisão conforme [evidência compartilhada](../../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `ac65ebe00752e45d107606364d1b448e9585205ecc5ffce29ed4cf1cf73d705d` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

StoneformingAffix: conjunto de candidatos de flores (tags small_flowers, tall_flowers e flowers); seleção e conversão pelo fluxo comum Shears. Exclusividade com Leafforming na seleção de afixos, não bloqueio global. Sem geração adicional de loot.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shears/effect/gardening; codec apotheosis:stoneforming; tipo basic_effect; categorias apotheosis:shears. Recurso #apotheosis:gardening_candidates. Peso 25 qualidade .1; exclusive_set apotheosis:shears/effect/leafforming. [gardening.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shears/effect/gardening.json); blob Git SHA-1 `fdf18f6b7aadc27fbed93950ce901c62edfe4eab`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

[StoneformingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/StoneformingAffix.java) canApplyTo exige categoria SHEARS, sem restrição explícita de raridade; isLevelIndependent true. onItemUse(AffixInstance,UseOnContext):InteractionResult só aceita bloco candidato diferente do target e player agachado; sem null-check local do player nessa conjunção. Servidor salva STONEFORMING_TARGET e envia mensagem, retorna SUCCESS também no cliente; caso contrário delega ao default null. getTarget lê componente, se inválido/ausente usa primeiro holder do conjunto ou AIR se vazio. Seleção é tipo de bloco, não estado/posição persistida; [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) componente apotheosis:stoneforming_target persistente por codec de block e networkSynchronized. modifyLoot(AffixInstance,ObjectArrayList<ItemStack>,LootContext):void exige BLOCK_STATE de candidato; percorre loot já gerado e troca apenas BlockItem cujo bloco também candidato por stack.transmuteCopy(target); [ItemStack.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/item/ItemStack.java) Yarn withItem copia count e patch de componentes para novo tipo; não adiciona drops nem transforma bloco no mundo. Sem mana/CD/proc RNG/raio próprios; durabilidade e regras de colheita continuam nativas. A ordem de tags e a disponibilidade real do pool dependem de reload/datapack; sem presumir primeira entrada específica. Tag [gardening_candidates.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/tags/block/gardening_candidates.json) blob 433f118ec860b2690478f01970d539994a5a94d2, replace false, inclui #minecraft:small_flowers, #minecraft:tall_flowers e #minecraft:flowers (IDs sem namespace na fonte resolvem minecraft). Não converte qualquer planta fora dos tags.

## Parâmetros e escalonamento

Sem mapa de raridades/nível no codec; alvo selecionável no conjunto de candidatos, independente de L. A geração real depende das regras de loot/raridade.
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
