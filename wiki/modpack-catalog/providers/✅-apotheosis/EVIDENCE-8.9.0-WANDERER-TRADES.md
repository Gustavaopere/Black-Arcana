# Evidência — negociações e spawn do Wandering Trader 8.9.0

## Proveniência e escopo

[Apotheosis](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0), revisão 7dd7cec26830074f1745529eb8f1f533092733d0; artefato físico prévio e divergência de versão em [EVIDENCE-8.9.0-PHYSICAL-DRIFT.md](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). [Placebo 9.9.4](https://github.com/Shadows-of-Fire/Placebo/tree/c3646b6bfd8473bdf2318dbdf5a8cdbf24d811b2); [NeoForge 21.1.250](https://github.com/neoforged/NeoForge/tree/327897179428559b4dd7fd29ef3f9f83aa40452f). Host auxiliar [Soumeh/1.21.1-Deobfuscated](https://github.com/Soumeh/1.21.1-Deobfuscated/tree/414d16968de22d168f6b636a9e8d1f80401161d7), namespace Yarn, decompilação de terceiros, não código oficial Mojang. Correspondência semântica host confrontada com assinaturas e constantes dos mixins e patch NeoForge; não se afirma equivalência binária ou execução.

Recorte 242→246: três codecs próprios de criação/despacho de ofertas e modificação independente da disponibilidade do trader. 36 JSONs: 10 automatic idênticos, 10 templates raros e 16 basic de Placebo. Lidos 27 blobs distintos: 1 automático (mesmo SHA-1 Git nos dez caminhos), 10 raros, 16 basic; não contar template/repetição como comportamento independente. Composição de encantamentos existentes não cria encantamento/cast próprio. Três codecs no escopo mesmo sem instância stock de affix_trade explícito porque são rotas registradas extensíveis por datapack. Inventário integral aberto.

## Classes e recursos consultados

| Repositório e caminho relativo | SHA-1 Git blob |
|---|---|
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/affix/trades/AffixTrade.java | b8185bf8d92204a1b92f49a45e1d96daee8c0f90 |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/affix/trades/AutomaticAffixTrade.java | 1e69e3c527739ed18e37a010b305844a479e780c |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/affix/trades/TieredTrade.java | 4e0700c07f8046dec5fd72d847aa99941f7e064d |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/data/WandererTradesProvider.java | c82ebca2b6760f4aac139c098e8d2557e377fcaf |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/mixin/WandererSpawnerMixin.java | 58d5552ce1cef4787b1d9ad724f02553c2b38346 |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/Apotheosis.java | 5019054fee83fa44e2dcd602f283bddadecb1cca |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/Apoth.java | 8d769dc50cccffe83e668564c94b743c0dbbdd35 |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/AdventureConfig.java | 374372e46c77188ce86dfb0f00201d32f8d89083 |
| Apotheosis: src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java | a0c86979a54a3ecc34ce4d36b02b2049f618e103 |
| Apotheosis: src/generated/resources/apotheosis.mixins.json | e350ac8e56b628da7c5cdaab2eb66bfeebd175f7 |
| Placebo: src/main/java/dev/shadowsoffire/placebo/systems/wanderer/BasicWandererTrade.java | 545d8578423687ea6a0217469d47f533ed74eb51 |
| Placebo: src/main/java/dev/shadowsoffire/placebo/systems/wanderer/WandererTrade.java | 27820a69643b1f80f82ba6a54aa14c4dce22f494 |
| Placebo: src/main/java/dev/shadowsoffire/placebo/systems/wanderer/WandererTradesRegistry.java | 61451b01d180dfacb473d2ecef89562b9ce32516 |
| Placebo: src/main/java/dev/shadowsoffire/placebo/PlaceboConfig.java | f86f505902a22416645e8aa2f036c4a8d4a0ae51 |
| NeoForge: src/main/java/net/neoforged/neoforge/common/BasicItemListing.java | dd80b93ee2d49d6692efe171058f6b160209a355 |
| NeoForge: src/main/java/net/neoforged/neoforge/event/village/WandererTradesEvent.java | ba3766f6d93bbd58e40eb19cbf7f4f8f71eaa0d0 |
| NeoForge: patches/net/minecraft/world/entity/npc/AbstractVillager.java.patch | 358a10203b76facc8488bf34516641c752532cf2 |
| Host auxiliar: minecraft/src/net/minecraft/world/WanderingTraderManager.java | 546120e6909f404047545aad4e916640f03a5f58 |
| Host auxiliar: minecraft/src/net/minecraft/entity/passive/WanderingTraderEntity.java | 72d3a88c8d5ffdb9b71e2987db3abf4fab4a6d0f |
| Host auxiliar: minecraft/src/net/minecraft/entity/passive/MerchantEntity.java | 48a078bb80be995452626217e7d5778cbd79d88f |
| Host auxiliar: minecraft/src/net/minecraft/village/TradeOffer.java | 07be35b488f2ccd970a5c24a961cf699125046ef |

## Registro, seleção e liquidação

Apotheosis.java registra affix_trade, automatic_affix_trade e tiered_trade no registry Placebo. WandererTradesRegistry usa pasta wanderer_trades, codec default placebo:basic_trade; beginReload limpa listas norm/rare; onReload recompõe por isRare. replaceTrades(WandererTradesEvent) opcionalmente limpa pools host (Clear Generic Trades e Clear Rare Trades, defaults false), adiciona listas respectivas. NeoForge documenta evento de reload de tags e seleção de ofertas genéricas e uma rara. Na rota host não experimental do espelho, cinco genéricas bem-sucedidas até esgotar pool (retira listing sorteado, reitera quando null), uma rara sorteada (null não substituído); TRADE_REBALANCE tem outra rota de listas, não alegar configuração instalada. Dez JSONs não garantem porcentagem de oferta. Reload do registry não prova regeneração das ofertas existentes.

MerchantEntity.getOffers cria lista preguiçosamente no servidor; NBT Offers serializa lista, incluindo custos, output, usos, limite, rewardExp, specialPrice, demand, priceMultiplier e xp (TradeOffer.CODEC). Comprador pode diferir do jogador próximo usado no sorteio. Primeiro preço efetivo host é clamp(base + max(0,floor(base*demand*priceMultiplier)) + specialPrice,1,maxStackSize); segundo custo não sofre essa fórmula. Uso incrementa uses e chama recompensa; limite e consumo são authority host. XP declarado é merchantExperience; WanderingTraderEntity.afterUsing solicita orb 3+nextInt(4) se rewardExp verdadeiro, não 100/500/1000 XP ao jogador. Patch NeoForge de AbstractVillager posta TradeWithVillagerEvent após recompensa/critério; ponto observável, não hook mutador autorizado. Marker from_trader produzido antes da compra nos dois codecs de affix e persistente (boolean codec), não recibo de liquidação.

## Recursos stock gerados

Caminhos src/generated/resources/data/apotheosis/wanderer_trades/. Os dez affix/automatic_1.json … automatic_10.json têm blob 7aa03b33d157d84a6126c33513b7e05e4beaea1c (type automatic_affix_trade, entries=[]; defaults restantes). Cada linha rara tem o mesmo listing para Summit/Pinnacle, maxTrades default 1, priceMultiplier default 1, rare=true. Encantamentos sem prefixo abaixo são minecraft; AE=apothic_enchanting, AS=apothic_spawners. Valores declarados nos outputs, não garantia de aplicação acima do max level em todos os consumidores.

| rare_gear ID | Inputs base | Output | Encantamentos e níveis | XP merchant | Condição | SHA-1 blob |
|---|---|---|---|---:|---|---|
| arachnids_fear | 1 diamond_sword + 45 emerald | diamond_sword | bane_of_arthropods 10; fire_aspect 5; looting 5; mending 1; unbreaking 5 | 500 | nenhuma | 6ab96fef3b0b2fa6d0f36d2beb172d3704d4ea5d |
| bonesplitter | 1 diamond_axe + 64 emerald | diamond_axe | AE:scavenger 2; AS:capturing 2; looting 5; mending 1; sharpness 10; unbreaking 3 | 500 | AE e AS | f9c48168d99148a4eb998d31543e78018a242107 |
| captive_dreams | 1 diamond_sword + 45 emerald | diamond_sword | AS:capturing 5; looting 4; mending 1; sharpness 5; unbreaking 5 | 500 | AS | f1da4654a261d9b2bfc1b252d2025eb82ddd516d |
| eternal_vigilance | 64 diamond + 32 phantom_membrane | diamond_sword | AE:life_mending 5; AE:scavenger 5; looting 5; sharpness 10; unbreaking 5 | 1000 | AE | 471270ad38c36e031ddde80f80919b17434995dc |
| greatplate_of_eternity | 1 diamond_chestplate + 55 emerald | diamond_chestplate | AE:berserkers_fury 2; mending 1; projectile_protection 5; protection 5; unbreaking 5 | 500 | AE | 9a2bf51293d16892df6c531a574cfe48d888b765 |
| rune_forged_greaves | 1 diamond_boots + 45 emerald | diamond_boots | AE:stable_footing 1; feather_falling 5; mending 1; protection 5; unbreaking 5 | 500 | AE | 0b4ce6787434e0a31e0047a22da95444f998d4f9 |
| stonebreaker | 1 diamond_pickaxe + 45 emerald | diamond_pickaxe | AE:boon_of_the_earth 4; efficiency 5; fortune 4; mending 1; unbreaking 5 | 500 | AE | 3ba89c222ffe7cd4264218a32b674df23430946c |
| thunder_forged_legguards | 1 diamond_leggings + 55 emerald | diamond_leggings | AE:rebounding 10; mending 1; protection 5; unbreaking 5 | 500 | AE | 61fb259215172307fa31800fa335eb06336d1958 |
| timeworn_visage | 1 diamond_helmet + 45 emerald | diamond_helmet | aqua_affinity 1; mending 1; protection 5; respiration 5; unbreaking 5 | 500 | nenhuma | 1a533374e3b83bde9aebb79799e53364a57d4ecc |
| treecapitator | 1 diamond_axe + 45 emerald | diamond_axe | AE:chainsaw 1; efficiency 10; mending 1; silk_touch 1; unbreaking 5 | 500 | AE | aae4c57d44e1c4ed6d188d6371cb61b7f8cf6419 |

Basic trades stock, inputs esmeraldas, multiplicador default 1, segundo custo ausente:

| ID | Custo | Output count | Usos | XP merchant | Rare | SHA-1 blob |
|---|---:|---:|---:|---:|---|---|
| beacon | 25 | 1 | 1 | 50 | sim | de504d415e0217c609807ee228549599009380b3 |
| blaze_powder | 1 | 3 | 5 | 5 | não | 770e52b584105dc0426543ecfe26d5b6a754ea14 |
| diamond | 3 | 1 | 5 | 15 | não | d2d67893546cfeb2d2332ab6fe4e0709a56cb515 |
| diamond_horse_armor | 6 | 1 | 1 | 50 | não | 9a426439b4b75b1da4461f132d256f720dbb143e |
| enchanted_golden_apple | 15 | 1 | 1 | 15 | sim | 4ea8a580bb3760b563ae6569439a3280bca6cba1 |
| eye_of_ender | 2 | 1 | 3 | 15 | não | 8244b66573608503e8b2cbc5a4a9b8f868a6596f |
| gold_ingot | 2 | 1 | 8 | 5 | não | c4185b47d4f338eb44187eff5dc11270a6d8f12e |
| golden_horse_armor | 4 | 1 | 2 | 30 | não | 7ba63cae39f2a0e6506013a033b68c6267de0591 |
| iron_horse_armor | 2 | 1 | 3 | 15 | não | 645a7a3af4d7d115f378e7153f7326475d96e779 |
| iron_ingot | 1 | 3 | 15 | 5 | não | 27c21d6ebe80fd1d6cdde6c69144236c0f8be2e2 |
| prismarine_shard | 4 | 5 | 5 | 15 | não | 0232313c0ae00f40641a7027bc7c28073a1ed7cd |
| saddle | 2 | 1 | 2 | 30 | não | 220309dc575cea3ffebcf4d49bf47948bce0514e |
| skeleton_skull | 4 | 1 | 5 | 15 | não | d3115cb53a4ced93c1128f3842f7962ec4874452 |
| totem_of_undying | 10 | 1 | 1 | 50 | sim | f55f12fc2702ae2d6aa82e254d074717ab3420bf |
| wither_skeleton_skull | 5 | 1 | 5 | 15 | não | 21da9d5fd2ee92599e70d2035920cb3694c3bc0e |
| zombie_head | 2 | 1 | 5 | 15 | não | c6ae5ee1718209e11fe43cee9131f3c1157eff1c |

## Reprodução e limites

git show <pin>:<path>, git rev-parse <pin>:<path> em cada repositório indicado. Árvore release enumerada sem truncamento; blobs não são SHA-256 do JAR. Compare 8.8.0 a 8.9.0 mostrou alteração do gerador WandererTradesProvider, nenhuma alteração listada nos três codecs/mixin nem nos 36 JSONs: não transferir automaticamente certificados; dependências e binário não equivalentes. Modlist #030 e dossiê na revisão d487474675ac20a6fd11491c9e26fc1a031302e0 permanecem 8.8.0, identidade física anterior 8.9.0. Próximo recorte: demais mixins e rotas opcionais que alterem efeito, sem duplicar gemas/afixos certificados; 10 Twilight parciais. NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED.

## Complemento diferencial — versão declarada 8.8.0 / Placebo 9.9.2

A modlist declara 8.8.0 e Placebo 9.9.2; a identidade física anteriormente registrada 8.9.0 não resolve a divergência de instalação. Comparação de árvores Git não truncadas das releases [Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6) e [8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0), e [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/tree/d0ca04e61ff805461fbc957e38f3f3741e18cdae) e [9.9.4](https://github.com/Shadows-of-Fire/Placebo/tree/c3646b6bfd8473bdf2318dbdf5a8cdbf24d811b2). Os `gradle.properties` de Apotheosis fixam em ambas as revisões Placebo 9.9.2, AA 2.10.0, AE 1.6.2, Spawners 1.4.0 e NeoForge 21.1.235 como versões de build, não a instalação; não presumir que a dependência mais nova seja automaticamente exigida. O modlist documenta outro host (21.1.250).

- 36/36 JSONs gerados em `src/generated/resources/data/apotheosis/wanderer_trades/` são idênticos por path/blob; 37/37 Java blobs no recorte `loot/`, `tiers/`, `affix/trades/` também idênticos. Preserva a base dos preços, filtros, pesos e seleção documentados; não prova equivalência transitiva de dependências ou do item gerado. Os três codecs de trade permanecem registrados na 8.8.0 em Apotheosis.java (blob a91bf132ea7508dea46ab3885513daeb171bf003). Os registros do loot category e componentes pertinentes são encontrados em Apoth.java (blob 7a26c869e82ba1376746dffa7c5a4822d19fd3f2); não transferir comportamentos exclusivos de novos afixos/bonus da 8.9.0.
- `WandererSpawnerMixin.java` blob comum 58d5552ce1cef4787b1d9ad724f02553c2b38346. O JSON obrigatório de mixins (8.8.0 b8b992e6a1a6ba6f39fba5361daf2850e8de04db; 8.9.0 e350ac8e56b628da7c5cdaab2eb66bfeebd175f7) mantém WandererSpawnerMixin nas duas listas; único mixin comum adicionado é AttributeInstanceMixin, nenhum removido. AdventureConfig.java permanece 374372e46c77188ce86dfb0f00201d32f8d89083. O algoritmo de spawn documentado tem a mesma fonte; não confundir com teste de aplicação do mixin.
- `WandererTradesProvider.java` muda de d09fb5fdb057209e3acd1eedf139e6b78b54a166 para c82ebca2b6760f4aac139c098e8d2557e377fcaf. O [diff oficial](https://github.com/Shadows-of-Fire/Apotheosis/compare/e825cd9dcb9a6fff5e163659812ff32390e343a6...7dd7cec26830074f1745529eb8f1f533092733d0) mostra a chave Capturing movida do gerador para ApothicSpawnersCompat.CAPTURING, mantendo resource location apothic_spawners:capturing e níveis 2 e 5 nas duas ofertas afetadas. Nenhuma alteração no JSON gerado; não é uma nova rota de trade.
- Os quatro blobs Placebo de trade/configuração da tabela anterior permanecem idênticos entre 9.9.2 e 9.9.4. WandererTradesRegistry() chama DynamicRegistry(LOGGER, "wanderer_trades", false, true): o terceiro argumento desativa sync do próprio registry e o quarto habilita subtipos. registerToBus() registra SyncManagement somente quando synced=true; ofertas concretas continuam sujeitas à serialização e sincronização próprias do host, que são diferentes do sync de definições JSON. Não inferir que os três codecs de trade sejam enviados ao cliente por este registry.
- Fronteira que impede generalização da igualdade dos blobs: [diff Placebo](https://github.com/Shadows-of-Fire/Placebo/compare/d0ca04e61ff805461fbc957e38f3f3741e18cdae...c3646b6bfd8473bdf2318dbdf5a8cdbf24d811b2). DynamicRegistry.java passa de 178e03630d1665dc73f52e0eb6dc8cb87008d55a para 6d9223e2aa645b651716c15438ca49cb062fbb2c; validateExistingHolders() em 9.9.2 inclui todos os holders não vinculados no erro, 9.9.4 exclui o próprio emptyHolder(). Não inferir chamada deste método em todas as rotas. Para registries com synced=true, syncAll(OnDatapackSyncEvent) em 9.9.2 envia para o jogador do evento ou todos; 9.9.4 filtra relevantPlayers por hasChannel(Start.TYPE), pula envio se lista vazia. ReloadListenerPayloads.java (bb3c7b3bdb9d2c427d1b7f3fb74dcfe3cab40788 → b2b2d6b29dfa0b26f5e7ae3b43bbb1a0489f1be3) declara Start/Content/End opcionais na 9.9.4. A mudança não torna o registry wanderer_trades sincronizado, nem comprova compatibilidade de cliente sem mod.

Reprodução: comparar `git ls-tree -r <revision>` para os prefixos descritos e os quatro arquivos Placebo; ler os diffs pinados e os construtores e registros descritos. Esta é evidência complementar de fonte para os quatro contratos de comércio na versão declarada, não novo certificado SHA-exato, transferência automática de certificado, prova de runtime, QA ou afirmação de paridade global. Preservados os certificados vigentes 8.9.0 e históricos 8.8.0; NO_MUTATION / fail-closed.
