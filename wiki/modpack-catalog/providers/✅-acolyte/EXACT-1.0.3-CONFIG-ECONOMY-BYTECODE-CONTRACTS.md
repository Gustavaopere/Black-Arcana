# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`config/` + `economy/`)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| ZIP | 469 entradas (359 arquivos, 110 diretórios); 93 classfiles (66 externas, 27 internas/anônimas) |
| TOML embarcado | `modId="acolyte"`, `version="1.0.3"`, NeoForge `[21.1.205,)`, Minecraft `[1.21,1.21.1]` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): a igualdade publisher↔instalado está provada por hash exato como **evidência suplementar**. O gate canônico de prova de fechamento permanece `installed_artifact_identity=NOT_VERIFIED` por desenho — este dossiê não altera o manifesto nem o escopo `CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY`, e não modifica validadores ou CI. A leitura é somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21.0.12, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\jar.exe' tf  '<JAR autorizado>'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
```

Os dumps completos usados nesta auditoria ficam em `scratch/acolyte-103-evidence/` (fora do repositório): `javap_config.txt`, `javap_economy.txt`, `javap_horn_merchant.txt`. O catálogo não publica disassembly nem implementação; registra apenas classe, método, descritor, PC e constante necessários ao contrato.

## 2. Recorte e universo deste dossiê

Este dossiê cobre **15 objetos independentes** em duas famílias, em ordem alfabética:

- `config/` (3): `client-server-empty`, `village-tavern-placement`, `village-tavern-weights`.
- `economy/` (12): `elixir-sell-trade`, `focus-sell-trade`, `misc-sell-trade`, `ore-sell-trade`, `potion-sell-trade`, `random-curio-trade`, `random-ink-sell-trade`, `random-scroll-trade`, `rune-sell-trade`, `simple-trade`, `upgrade-orb-sell-trade`, `weapons-sell-trade`.

As 59 fichas restantes do provider (74 no total) permanecem com o estado anterior; este lote **não** fecha o universo integral de Acolyte (`provider_universe_closed=false`). Os 15 objetos são superfícies de configuração e fábricas de oferta; nenhum registra `AbstractSpell` próprio. As 31 referências explícitas a magias do host permanecem em [EXACT-1.0.3-HOST-SPELL-REFERENCES.md](EXACT-1.0.3-HOST-SPELL-REFERENCES.md) sob autoridade do Iron's.

## 3. Contratos de `config/` — bytecode verificado

`net/raptorzizi/acolyte/config/ModClientConfigs.class` e `ModServerConfigs.class` têm `<clinit>()V` PCs 0–19 que apenas constroem `builder(SPEC)` e atribuem `SPEC`; nenhuma chamada `define`/`defineInRange` aparece nessas duas classes. `AcolyteMod.<init>(Lnet/neoforged/bus/api/IEventBus;Lnet/neoforged/fml/ModContainer;)V` registra `SERVER` @101–122 e `CLIENT` @125–146; `COMMON` @77–98. O nome de arquivo registrado não prova geração/carga física do TOML.

`ModCommonConfigs.class` define 5 strings e 10 inteiros: cada `define(...)` @71, 151, 231, 311, 391 e cada par `defineInRange(...III)` @91/112, 171/192, 251/272, 331/352, 411/432. `isValidPool(Ljava/lang/Object;)Z` @0–29 aceita literalmente `streets`, `houses`, `both`, `disabled`; default `streets`. Os dez pesos usam intervalo inclusivo **1–100**, defaults 3 (streets) e 12 (houses).

`ModVillageAddition.addNewVillageBuilding(Lnet/neoforged/neoforge/event/server/ServerStartingEvent;)V` (PCs 0–264) lê as 15 opções em @44–261 e chama `addTavern(Lnet/minecraft/core/Registry;Lnet/minecraft/core/Registry;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;II)V` em @85, 129, 173, 217 e 261. Nesse método separado (PCs 0–196), o `lookupswitch` de strings está @7–93, o `tableswitch` de destino @95 e os ramos de seleção em @120–137 (streets), @140–158 (houses) e @161–193 (both); `disabled` cai no `default` e retorna sem adição em @196. `addBuildingToPool(Lnet/minecraft/core/Registry;Lnet/minecraft/core/Registry;Lnet/minecraft/resources/ResourceLocation;Ljava/lang/String;I)V` @48–118 insere template legado, projeção rígida e processador vazio no pool; pool ausente é ignorado @11–28. Aplicação ocorre no início do servidor, não em vilas já geradas.

## 4. Contratos de `economy/` — bytecode verificado

Todas as fórmulas abaixo vêm de `net/raptorzizi/acolyte/player/AdditionalWanderingHornTrades$*` no JAR SHA-exato. `U{a,b}` denota `RandomSource.nextIntBetweenInclusive(a,b)`, inteiro inclusivo.

| Objeto | Classe / método | Seleção e parâmetros verificados |
|---|---|---|
| SimpleTrade | `SimpleTrade.<init>` @0–9; `of` @0–8; `getOffer` @0–14 | `BiFunction<Entity,RandomSource,MerchantOffer>` delegado sem filtro; pode retornar null |
| SimpleSell | `SimpleSell.<init>` @0–14; `lambda$new$0` @0–45 | preço `max(1, U{minPrice,maxPrice})` @0–13; `MerchantOffer(...,maxTrades,0,0.05f)` @39–42 |
| Elixir | `ExilirSellTrade.<init>` @0–11; `lambda$new$0` @0–217 | 3 lesser / 4 greater; `iload_2` primeiro na captura; greater se flag2 ou `nextBoolean()` quando flag1=false; preço U{3,4}/U{2,3}; usos 3, XP 1, 0,05 |
| Focus | `FocusSellTrade.lambda$new$0` @0–120 | 7 referências (4 host + 3 vanilla), 1/7; U{1,2} Demon Horn, 12 usos, XP 5, 0,05; estende `SimpleTrade` do **host** |
| Misc | `MiscSellTrade.<clinit>` @0–380; `createOffer` @0–49 | 20 entradas; XP 5, 0,05; merchant embaralha 20 e toma 2 sem reposição (`updateTrades` @10–58) |
| Ore | `OreSellTrade.lambda$new$0` @0–120 | 3 entradas; Dark Horn; XP 10, 0,05; categoria 1/2 com upgrade orb |
| Potion | `PotionSellTrade.lambda$new$1` @0–219; `lambda$new$0` @0–17 | filtro `BuiltInRegistries.POTION` com efeitos não vazios; fallback `Potions.AWKWARD`; primeiro efeito: `a=getAmplifier`, `d=getDuration/1200` (`idiv` @130); custo `U{3,4}+2a+d`; 3 usos, XP 1 |
| Curio | `RandomCurioTrade.lambda$new$0` @0–128 | somente servidor; loot `irons_spellbooks:magic_items/basic_curios`, contexto EMPTY, primeira stack; null se vazia; U{18,23}, 1 uso, XP 15, **0,5** |
| Ink | `RandomInkSellTrade.<init>()` @0–5 / `(Z)` @0–10; `lambda$new$0` @0–154 | normal `4×rarity+U{1,2}`, 3 usos; alto `2+4×rarity+U{1,2}`, 2 usos; XP 5, 0,05 |
| Scroll | `RandomScrollTrade.<init>(SpellFilter)` @0–62 / `(SpellFilter,FF)` @0–15; `getOffer` @0–132 | nível `1+trunc(M×minQuality)` .. `1+trunc((M-1)×maxQuality)` @18–47; `none()`→null @9–17; custo `3×rarity+U{3,4}` @65–85; `ISpellContainer.createScrollContainer` @54–64 |
| Rune | `RuneSellTrade.lambda$new$0` @0–231 | 12 referências 1/12; U{7,12} Demon Horn, 3 usos, XP 5; estende `SimpleTrade` do **host** |
| Weapons | `WeaponsSellTrade.lambda$new$0` @0–339 | 11 entradas 1/11; 1 uso, XP 10, 0,05; sem encantamento/preenchimento de spell neste método |

`HornMerchantEntity.updateTrades()V` é o consumidor comum e foi verificado separadamente: `MiscSellTrade.ENTRIES` embaralhado @10–58 (2 de 20); `FocusSellTrade` sempre @59–84; par `PotionSellTrade(null)` / `ExilirSellTrade(false,false)` embaralhado e limitado a 1 @85–144; `RandomInkSellTrade()` sempre @145–170; scroll `[0,0.25]` sempre e `[0.3,0.8]` quando `nextFloat()<0.7` @171–237; quarteto curio/arma/rune/high-ink embaralhado e limitado a 1 @238–331; minério/upgrade-orb 1/2 @332–410; nulos removidos ao final. Todas as probabilidades são **construídas no bytecode**, não frequências observadas em jogo.

A distinção de proprietários foi confirmada na assinatura binária: `FocusSellTrade` e `RuneSellTrade` estendem `io.redspace.ironsspellbooks.player.AdditionalWanderingTrades$SimpleTrade`; os demais usam `net.raptorzizi.acolyte.player.AdditionalWanderingHornTrades$SimpleTrade` ou implementam diretamente `VillagerTrades$ItemListing` (`MiscSellTrade`, `RandomScrollTrade`). Não intercambiar esses owners.

## 5. Limites, autoridade e validação

A cadeia causal para em `MerchantOffer` vanilla e nas APIs do host: Acolyte controla seleção, preço-base, usos e XP da oferta; Iron's mantém spells, mana, itens, scrolls, loot tables e efeitos dos produtos; Black Arcana mantém runtime próprio e `WorldEffectPolicy`. Preço-base não é preço efetivo de menu; `maxUses` não é cooldown; nenhuma fábrica implementa refresh/restock, persistência própria, débito duplo ou aplicação do efeito do produto.

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Conflito de licença (ARR nos publishers vs. MIT no TOML) permanece registrado sem inferir permissão de redistribuição. Boot, geração efetiva com registros reais, pool vazio, esgotamento, débito/entrega/XP uma única vez, preço final, relog/reload, dois jogadores e proteção continuam `NOT_TESTED`. Nenhuma Stage, hook, adapter, runtime ou implementação na `main` foi promovida.
