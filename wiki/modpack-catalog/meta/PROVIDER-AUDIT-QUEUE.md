# Fila operacional de auditoria dos providers mágicos

## Override corrente - 2026-12-18 - Gaze 1.1.7.1 static fichas 27/27 documented (conditional, +0 strict)

Documentation-only closure of the Gaze static ficha set under the already-closed exact artifact `gaze-1.1.7.1.jar` (SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`). The provider folder `✅-gaze` now carries **27/27 static fichas** (1 Gaze-owned Iron's spell `soulward-shield` + 26 Spirit Rites across the 7 elements) with per-claim SHA-exact bytecode evidence and reproducible `javap`/script commands. Twelve obsolete `corrupt-gaze-*.md` fiches from commit `e596b80f9` (broken `ficha/` links, no unique evidence) were superseded; element INDEXes carry a reconciliation note. **No semantic or structural count changes**: the 26 Spirit Rites remain `COUNTED_CONFIG_CONDITIONAL` on the unavailable deployed COMMON `disableGazeRites` value, so the strict minimum (1851), the global denominator and the `164 = 162 ? + 2 ??` folder states are all unchanged. The `gaze.prevent_zombify` tag is documented as set-with-no-consumer (NÃO VERIFICADO, fail-closed). Details: [`../providers/✅-gaze/INDEX.md`](../providers/%E2%9C%85-gaze/INDEX.md). The override sections below this one remain historical snapshots.

## Override corrente - 2026-10-08 - physical JARs received and inspected

Matching user-supplied physical bytes have resolved the *missing raw-JAR* blocker for both providers. The physical Traveloptics 33-root registry and Deeper and Darker 3-root action inventory are now directly confirmed. **Current global strict minimum: 1851**, with **+2 exact Deeper portal/staff**, **+0 Traveloptics**. Structural provider-folder states stay **164 = 162 ✅ + 2 ⚠️** until the residual deployed gates are resolved. Traveloptics still needs Blackout survival reachability, in-process serializer/registry runtime observation and Aqua cross-provider authority. Deeper's Soul Elytra remains gated by current deployed `config/deeperdarker-common.toml -> soulElytraCooldown`; the six-mixin active JSON list must not be mistaken for full-pack NeoVitae runtime PASS. Do not repeat raw-JAR acquisition requests or publisher repack-matrix searches: the raw bytes are now available in the conversation but are **not** copied into the repository. Previous 'missing physical bytes' sections below are historical.


## Override corrente — 2026-10-07 — evidence-capture ceiling

Esta seção prevalece sobre o override de 06/10 para os dois diretórios ainda ⚠️.

- Black Arcana canônico após PRs #676 e #678: `main@17c6c7428906a743a711df48f93bec9a68287078`;
- árvore estrutural permanece **164 = 162 ✅ + 2 ⚠️**;
- únicos diretórios ⚠️: **Traveloptics** e **Deeper and Darker**;
- mínimo semântico estrito reconstruível permanece **1849**; nenhum dos dois providers recebe promoção strict por infraestrutura de coleta;
- ambos os blockers já possuem rotas bounded no coletor canônico `docs/qa/provider-catalog-deployed-evidence-collector.py`;
- portanto o próximo avanço autorizado depende de **evidência current/deployed nova**, não de novo scaffolding genérico.

### Ceiling dos dois blockers

1. **⚠️ Traveloptics 4.4.0.1-1.21.1** — o coletor agora:
   - compara o JAR instalado com o SHA-1 físico corrente `7b74816e89cc15dd0b5a31d9ea1e456024e8fae4`;
   - procura `traveloptics:blackout` e os quatro marcadores genéricos já auditados em KubeJS/FTB Quests/world datapacks;
   - retém overrides Iron's do namespace `traveloptics` apenas para `enabled`, `school` e `allow_crafting`;
   - pode ingerir o probe schema 4 que liga o arquivo FML-loaded ao registry/serializers no mesmo processo.
   O que ainda falta é a **captura da instância física atual** e/ou os bytes atuais: registry exact-current, serializer pair `distinct_codec_instances=true`, rota survival específica de Blackout e resolução Aqua continuam fail-closed.

2. **⚠️ Deeper and Darker 1.4.1** — o coletor já:
   - compara o JAR instalado com o SHA-1 físico corrente `83f7edd0a8516b2767c2cda7a3b2402f9e290d88`;
   - lê estruturalmente apenas `config/deeperdarker-common.toml -> soulElytraCooldown`, aceitando somente inteiro observado em `-1..12000` e sem substituir o default de fonte.
   O que ainda falta é a **captura deployed desse valor** e, separadamente, uma bridge/inspeção dos bytes físicos atuais. O baseline público de três raízes continua +0 strict enquanto o denominador físico não for fechado.

**Não repetir:** repacks genéricos de Traveloptics, matrizes publisher/source-build de Deeper and Darker, buscas ranqueadas em logs como prova de ausência, nem criação de novos coletores equivalentes para superfícies já cobertas.

**Próximo input útil:** JSON emitido pelo coletor sobre a instância atual + probe schema 4 quando Traveloptics estiver carregado; ou materialização/autorização dos JARs físicos atuais para inspeção clean-room.

## Override corrente — 2026-10-06

Esta seção prevalece sobre números/filas históricas preservados abaixo.

- Black Arcana base deste batch: `main@4d6ff1f63bda925836af0b1b1c0a2702c7cbdf3a`;
- sibling físico/modlist: `neoforge-rpg-skilltree@de80b186357cad20ba5b81892a8682777e96e35a`;
- árvore atual de providers após batch 2: **164 = 162 ✅ + 2 ⚠️**;
- únicos diretórios ⚠️: **Traveloptics** e **Deeper and Darker**;
- categoria física sibling `Magic`: **97/97** dossiers mapeados;
- cobertura estrutural do ledger após batch 2: **164/164** diretórios atuais com disposição/referência semântica explícita;
- mínimo semântico estrito reconstruível corrente: **1849**;
- checkpoint **1858**: histórico; Ars Morph (+8) e Woodwalkers SpellBooks (+1) permanecem catalogados historicamente, mas estão ausentes do snapshot físico corrente e contribuem +0 ao numerador atual;
- denominador semântico final: **aberto**;
- denominador técnico cross-domain: **`PENDING REBASE`**;
- Iron's Spellbooks KubeJS: **✅ +0 strict** no evidence ceiling aceito; deployed `kubejs/` filesystem parity é QA separado e uma descoberta contraditória reabre o provider.

### Roteamento corrente

Os dois blockers de **catálogo de diretório** estão estacionados até surgir evidência nova:

1. **⚠️ Traveloptics 4.4.0.1-1.21.1** — current physical SHA-1 `7b74816e89cc15dd0b5a31d9ea1e456024e8fae4`; falta bridge/inspeção dos bytes físicos atuais, inicialização process-bound dos loot modifiers e rota survival atual de `traveloptics:blackout`. Não repetir repacks genéricos nem projetar o baseline publisher 33/33 como registry físico atual.
2. **⚠️ Deeper and Darker 1.4.1** — current physical SHA-1 `83f7edd0a8516b2767c2cda7a3b2402f9e290d88`; baseline público fecha 3 raízes, mas os bytes físicos divergem dos artifacts oficiais e falta bridge/inspeção direta + config implantada do Soul Elytra. Não repetir matrizes de repack/source-build já saturadas sem pista nova.

Além deles, providers ✅ podem manter **rotas de evidência implantada** sem reabrir a completude do diretório. A lista operacional canônica é [`CONDITIONAL-PROVIDER-CLOSURE.md`](./CONDITIONAL-PROVIDER-CLOSURE.md), atualmente com 14 rotas bounded: Asterism Arcanum, Gaze, Not Enough Glyphs 4.6.2, Somake Spells 1.0.9, Corail Tombstone 9.5.6, Mowzie's Mobs 1.8.2, Deeper and Darker 1.4.1, KubeJS Ars Nouveau 1.3.2, Traveloptics 4.4.0.1-1.21.1, Ice And Fire CE 2.1.2, ShadowsZ 1.1.9, Simply Swords: Cataclysm 1.0.2, Simply More Alpha 5 e Simply Swords 1.70.2.

`CROSS-DOMAIN-REBASE-2026-10-06-BATCH-2.md` adiciona Sky Aesthetics, Northstar Redux e YUNG's Better End Island como ✅ +0 e mantém Cold Sweat: Altitude fora do snapshot físico até revalidação pós-instalação.

**Próxima seleção:** só executar uma dessas rotas quando houver input deployed/current novo capaz de satisfazer o checklist específico. Sem novo config/script/datapack/runtime/byte evidence, não fabricar fechamento nem repetir auditoria já esgotada; passar ao próximo blocker com evidência nova.


## Autoridade histórica preservada

O snapshot imediatamente anterior está preservado byte-for-byte em [`PROVIDER-AUDIT-QUEUE-PRE-PHASE2AX.md`](./PROVIDER-AUDIT-QUEUE-PRE-PHASE2AX.md).

- Minecraft 1.21.1
- NeoForge `21.1.248`
- modlist física: **595 entradas top-level**
- SHA-1 da modlist: `7aaece7acbfb07ba4d0c66029042f36c50d046f0`
- estado de evidência pós-Phase 2BO: `main@34a5fd495da744800b32b051e38c6473c6f5ea15`; esse SHA incorpora o fechamento source-pinned de Farmer's Spell 1.0.5.1 da PR #214 e passou exact-SHA post-merge CI #2565 / run `34724351805`, incluindo unit tests, diff sanity, NeoForge build, built-JAR verification, Foundation GameTests, dedicated-server smoke e canonical QA artifact `10307207453` (`sha256:50b94c3efc207dfd143a10367cf234473ede7dbbc1f36b9acdd3d3ca1ccc67fa`);
- estado de evidência pós-Phase 2BP: `main@84e9635b446b605140ab349fa2edc51f3462d518`; PR #219 HEAD reconciliado `6e39a01273b77ba8accf85d49647b6ceff840e8a` passou Black Arcana CI #2577 / run `34730598682`, e o evidence merge SHA exato passou post-merge CI #2578 / run `34730783233`; essa tranche fecha Aeromancy Additions 1.2.8 em 10 identidades source-pinned;
- estado de evidência pós-Phase 2BQ: `main@bc5428b5855e4d5821d5bd901fb591a62ecf3cbe`; NON-MERGE PR #222 materializou o JAR exato de Ars Nouveau: Two-Way Portals 2.0.0 e run `34735280002` passou; durable PR #223 HEAD `0eec58c14e591f6d2c875172bec4e436f8e1d5cb` passou CI #2618 / run `34735444723`; o merge SHA exato passou CI #2622 / run `34735586680` e publicou QA artifact `10310957237` (`sha256:de930eaba7f0f5730810747050ec500b4d72ed793cfbdce0c8603e3af8d8cc9d`);
- estado de evidência pós-Phase 2BR: `main@4ab4ad990d453938e67f3d2b7cfa878bbe031ef0`; durable PR #226 fecha GTBC's Geomancy Plus 1.1.0-1.21.1 em 12 identidades `COUNTED_RELEASE_BOUNDED`; o exact merge SHA passou CI #2654 / run `34738972649` e publicou QA artifact `10311522907` (`sha256:c815f684a7a6dec192dd995bb6fbd6784c35faa0b0d21ae39bb9de89b93cec16`);
- estado de evidência pós-Phase 2BS parcial: `main@0bd1c04460e63a03b6b484b785247e75f6e44178`; PR #228 cataloga 33 identidades `traveloptics` exatas sem promoção strict/component; exact merge SHA passou CI #2682 / run `34741699505` e publicou QA artifact `10311724779` (`sha256:05e28f0dc516e3b51bbd9016a37816cd1854e45caeaa71745189b20297ae3813`);
- estado de evidência Phase 2BT: PR #239 fecha Vampire Spells Addon 0.0.9 como source-pinned `ZERO_BRIDGE_INFRA` e foi mergeada em `main@1c5091807a8773d378c34ffac2e737b5f08b545c`; o exact merge SHA passou Black Arcana CI run `34795795283` completo. Esta reconciliação posterior promove o componente #67 sem alterar o mínimo semântico;
- jarjar/internal não conta como provider top-level

## Métricas separadas

### Cobertura semântica de magias — métrica principal para o usuário

A reconstrução canônica após Phase 2BK fecha **1250 objetos mágicos semânticos**. Phase 2BL fecha Goety Iron 3.1 em **+14** e Goety Cataclysm 1.21.1-1.8.2 em **+52**, portanto o mínimo passa a **1316**. Phase 2BM fecha Ars Polymorphia 1.0.3 como bridge de resolução de conflitos de receita com **+0** magias semânticas independentes, Phase 2BN fecha Ars Sable 1.1.2 como bridge/infra espacial Ars Nouveau ↔ Sable com **+0**, Phase 2BO fecha Farmer's Spell 'n Spellbooks 1.0.5.1 com **+6 `COUNTED_SOURCE_PINNED`**, Phase 2BP fecha SnackPirate's Aeromancy Additions 1.2.8 com **+10 `COUNTED_SOURCE_PINNED`**, Phase 2BQ fecha Ars Nouveau: Two-Way Portals 2.0.0 como `ZERO_SEMANTIC_PORTAL_INFRA` com **+0**, Phase 2BR fecha GTBC's Geomancy Plus 1.1.0-1.21.1 com **+12 `COUNTED_RELEASE_BOUNDED`**, e Phase 2BT fecha Vampire Spells Addon 0.0.9 como `ZERO_BRIDGE_INFRA` com **+0**. Naquele checkpoint o mínimo permanecia **1344**. Reconciliações posteriores daquele recorte, incluindo o fechamento exato de Cataclysm: Ignis Soulfires 1.8.0 em **+8 `COUNTED_EXACT`**, levaram o mínimo estrito histórico dessa sequência a **1697**; este valor foi supersedido pelo override corrente acima. O denominador global continua incompleto e nenhuma porcentagem semântica é declarada.

A correção de contagem imediatamente anterior ao fechamento Alshanex continua sendo **Werewolves Leap +1**: a source exata 2.0.3.3 prova `LEAP` como `ActionSkill`, nó `SURVIVAL31` conectado à árvore normal e input dedicado processado pelo servidor/provider. Portanto Leap deixa de ser `CONDITIONAL` e Werewolves passa de 7 para 8 ações semânticas contadas. `hide_name` continua excluído como presentation-only; `no_leap_cooldown` continua sendo uma questão separada de refinement/acquisition.

GTBC's SpellLib 2.2.0 adiciona **0 magias semânticas independentes**. É infraestrutura de biblioteca/API compartilhada; atributos e helpers reutilizáveis não são identidades de spell próprias.

A Phase 2BJ substitui a reconciliação publisher-only anterior: o JAR exato Gaze 1.1.7.1 agora está hash-matched. Soulward Shield adiciona **+1**; os 26 Spirit Rites exatos permanecem `CONDITIONAL` por falta do valor COMMON implantado de `disableGazeRites`; 2 Geas e 8 runes são metric-excluded.

- delta semântico Werewolves: **+1**;
- delta semântico GTBC SpellLib: **+0**;
- delta semântico Ignis Soulfires: Spellbooks 1.1.0 Phase 2BK: **+0** (`ZERO_BRIDGE_INFRA` exact-artifact);
- delta semântico Cataclysm: Ignis Soulfires 1.8.0 — rebase cross-domain 01/10: **+8 `COUNTED_EXACT`**; physical SHA-1 = official publisher artifact; 8 active action roots with packaged owner-acquisition routes; tool modes/passive gear excluded;
- delta semântico Ars Polymorphia 1.0.3 Phase 2BM: **+0** (`ZERO_SEMANTIC_BRIDGE`; exact source-pinned; current-host runtime QA fail-closed);
- delta semântico Ars Sable 1.1.2 Phase 2BN: **+0** (`ZERO_SEMANTIC_BRIDGE`; exact source-pinned; spatial/compat infrastructure; current-host runtime QA fail-closed);
- delta semântico Farmer's Spell 1.0.5.1 Phase 2BO: **+6** (`COUNTED_SOURCE_PINNED`; seis Gluttony spells; Scroll Forge focus route fechada em nível de catálogo; current-host runtime QA fail-closed);
- delta semântico SnackPirate's Aeromancy Additions 1.2.8 Phase 2BP: **+10** (`COUNTED_SOURCE_PINNED`; dez Wind spells ativos; cinco registrations comentadas excluídas; Breeze Rod/Scroll Forge reachability fechada em nível de catálogo; current-host runtime QA fail-closed);
- delta semântico GTBC's Geomancy Plus 1.1.0-1.21.1 Phase 2BR: **+12** (`COUNTED_RELEASE_BOUNDED`; 10 Geo + 2 Holy; registry exato do publisher; Geo host-gate inheritance + focus reachability; Holy Umvuthi acquisition; current-host runtime QA fail-closed);
- delta semântico Ars Nouveau: Two-Way Portals 2.0.0 Phase 2BQ: **+0** (`ZERO_SEMANTIC_PORTAL_INFRA`; exact hash-matched artifact; 2 items + 3 recipes + 7 required mixins; zero spell/glyph/ritual/rite/ability surface; current-host runtime QA fail-closed);
- delta semântico Vampire Spells Addon 0.0.9 Phase 2BT: **+0** (`ZERO_BRIDGE_INFRA`; exact-release source-pinned; Iron's/Vampirism behavior overlay; runtime bridge QA fail-closed);
- delta semântico Gaze 1.1.7.1 Phase 2BJ: **+1**;
- delta semântico Alshanex 4.0.3: **+18**;
- delta semântico Cataclysm: Spellbooks 1.1.13: **+59**;
- delta semântico Somake 1.0.8-fix Phase 2BF: **+0** (`67 exact registry`, reachability/config efetivo ainda `CONDITIONAL`);
- delta semântico Leyline Spellbooks 1.0.3 Phase 2BG: **+14** (`14 exact unconditional registry identities`);
- delta semântico Goety 3.1.4 Phase 2BH: **+361** (`123 active Focus + 238 available distinct non-Focus rituals`);
- delta semântico Goety Iron 3.1 Phase 2BL: **+14** (`2 Focus + 12 distinct non-Focus rituals`);
- delta semântico Goety Cataclysm 1.21.1-1.8.2 Phase 2BL: **+52** (`28 Focus + 24 distinct non-Focus rituals`);
- mínimo estrito global após a reconciliação Phase 2BT: **1344**;
- denominador global: ainda incompleto;
- nenhuma porcentagem final de spells/magias é declarada enquanto inventories atuais permanecem abertas.

### Cobertura interna de componentes do catálogo

- Phase 2AY / PR #175 foi mergeada como `9a4e1cd6a462a278083ab946b5ed054864c3315e`;
- HEAD auditado `2260c46261ac9ab99d839f307fd7b4519d38eef2` passou Black Arcana CI #2420;
- o merge SHA exato de Phase 2AY passou Black Arcana CI #2421 com unit tests, diff sanity, NeoForge build, built-JAR verification, Foundation GameTest server, dedicated-server smoke e publicação do canonical QA JAR;
- Gaze / PR #180 foi mergeada como `03054438d1f126f48cb0b11b84c5d6589d677666`;
- o merge SHA exato da reconciliação Gaze passou Black Arcana CI #2434 com unit tests, diff sanity, NeoForge build, built-JAR verification, Foundation GameTest server, dedicated-server smoke e publicação do canonical QA JAR;
- a reconciliação Gaze permanece parcial e **não** cria novo componente canônico fechado;
- Phase 2BD / PR #186: HEAD auditado `acfcff0fca09b3c2f7b4fcf082618a970e1d19c0` passou Black Arcana CI #2464;
- PR #186 foi squash-mergeada como `95ec538ff1c34766450393522ce3affe1039d0dd`; o merge SHA exato passou Black Arcana CI #2465 com unit tests, diff sanity, NeoForge build, built-JAR verification, Foundation GameTest server, dedicated-server smoke e publicação do canonical QA JAR;
- Phase 2BM / PR #210: HEAD auditado `1b8d5d5761569f8ef1f3a32b7ece84cfb6ce6df6` passou Black Arcana CI #2543; squash merge `f2cdfe7b79d500540c281d70a76e8b6e3a77d311` passou exact-SHA post-merge CI #2544 / run `34713268914` com canonical QA artifact `10303624842` (`sha256:f4ff7ce2fac582f435f037f3a8dd29469df25d8889b895b0c168c2b0d6da0719`);
- Phase 2BN / PR #212: HEAD auditado `c4facc0286dab0b522bf2b09c5812ffdd935bd5d` passou Black Arcana CI #2553 / run `34720437808`; squash merge `c1c422b5ec72fe4308104f04282732d6c2f2bbc1` passou exact-SHA post-merge CI #2554 / run `34720646567` com canonical QA artifact `10306246238` (`sha256:a63f42f6746cc62e435e6a1c541daaed973b0b56d3dcc566cbc7cf4e9fa57e96`);
- Phase 2BO / PR #214: HEAD corrigido `d3a92c31d7ac5b38183224ef28c6737e721fc758` passou Black Arcana CI #2564 / run `34723967662`; squash merge `34a5fd495da744800b32b051e38c6473c6f5ea15` passou exact-SHA post-merge CI #2565 / run `34724351805` com canonical QA artifact `10307207453` (`sha256:50b94c3efc207dfd143a10367cf234473ede7dbbc1f36b9acdd3d3ca1ccc67fa`);
- Phase 2BP / PR #219: HEAD reconciliado `6e39a01273b77ba8accf85d49647b6ceff840e8a` passou Black Arcana CI #2577 / run `34730598682`; squash evidence merge `84e9635b446b605140ab349fa2edc51f3462d518` passou exact-SHA post-merge CI #2578 / run `34730783233`;
- Phase 2BQ / PR #223: HEAD `0eec58c14e591f6d2c875172bec4e436f8e1d5cb` passou Black Arcana CI #2618 / run `34735444723`; squash merge `bc5428b5855e4d5821d5bd901fb591a62ecf3cbe` passou exact-SHA post-merge CI #2622 / run `34735586680` e publicou QA artifact `10310957237`;
- Phase 2BR / PR #226: exact publisher-release registry e reachability audits fecham GTBC's Geomancy Plus em +12 `COUNTED_RELEASE_BOUNDED`; squash merge `4ab4ad990d453938e67f3d2b7cfa878bbe031ef0` passou exact-SHA post-merge CI #2654 / run `34738972649` e publicou QA artifact `10311522907`;
- Phase 2BT / PR #239: source/release audit fecha Vampire Spells Addon 0.0.9 como `ZERO_BRIDGE_INFRA`; durable merge `1c5091807a8773d378c34ffac2e737b5f08b545c` passou exact-SHA post-merge CI run `34795795283`;
- cobertura de componentes após esta reconciliação compartilhada Phase 2BT: **67/100 = 67%**; `vampire_spells_addon` é componente #67, sem promover runtime compatibility ou duplicar spell ownership.

O valor 67/100 nunca substitui a métrica semântica de magias.

## Phase 2BT — Vampire Spells Addon 0.0.9 — componente #67 / semantic +0

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `vampire_spells_addon` | `vampire_spells_addon-neoforge-1.21.1-0.0.9.jar` | OFFICIAL RELEASE/SOURCE-PINNED / IRON'S+VAMPIRISM BEHAVIOR OVERLAY / NO PROVIDER-OWNED SPELL-SCHOOL-RITUAL-ACTION REGISTRAR / `ZERO_BRIDGE_INFRA` / +0 SEMANTIC / COMPONENT #67 / RUNTIME QA FAIL-CLOSED |

Evidence: official release `1.21.1-0.0.9`, exact source target `xsharov/VampireSpellsAddon@2d36e94e67611a316b7311b11e4574b499025580`, release asset SHA-256 `8997f71035f29e4d2fe9e37dd76ca5f4b574906d1aed0914df6c119111570fed`; durable PR #239 merge `main@1c5091807a8773d378c34ffac2e737b5f08b545c`; exact post-merge Black Arcana CI run `34795795283` GREEN. No independent current physical-pack digest is preserved, so byte-for-byte equivalence is not claimed. Reflective bridge resolution, mixin/event ordering, effective serverconfig and live blood/mana/damage/cooldown behavior remain fail-closed.

## Phase 2BS — T.O Magic n' Extras / Traveloptics 4.4.0.1-1.21.1 — partial / +0 / component open

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `traveloptics` | linha física `4.4.0.1-1.21.1`; publisher file exato `6342780` | ⚠️ PARTIAL / 33 EXACT REGISTERED SPELL IDS / 32 RESIDUAL LOCALIZATION IDS EXCLUDED / `BLACKOUT` SURVIVAL REACHABILITY UNRESOLVED / STRUCTURAL `TOLootModifiers` CODEC WIRING RISK / +0 STRICT / COMPONENT OPEN / RUNTIME FAIL-CLOSED |

Audit anchors: exact artifact run `34740821956`, registry run `34740904391`, semantic 33/33 run `34741045570`, corrected runtime-risk run `34741368134`. Durable PR #228 merge `main@0bd1c04460e63a03b6b484b785247e75f6e44178`; post-merge CI #2682 / run `34741699505` GREEN; QA artifact `10311724779`. Phase 2BS does not allocate component #67 at that checkpoint and does not change **1344 / 66 of 100**. Keep T.O parked until authoritative runtime viability and `blackout` reachability are resolved.

## Phase 2BR — GTBC's Geomancy Plus 1.1.0-1.21.1 — componente #66 / semantic +12

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `gtbcs_geomancy_plus` | linha física `1.1.0-1.21.1`; publisher file exato `7041615` | EXACT PUBLISHER RELEASE ARTIFACT / 12 UNCONDITIONAL PROVIDER SPELL REGISTRATIONS / 10 GEO + 2 HOLY / EARTHSHATTER UNREGISTERED EXCLUDED / GEO HOST GATE INHERITANCE VERIFIED / GEO FOCUS + IRON'S SCROLL-FORGE CATALOG REACHABILITY / HOLY UMVUTHI ACQUISITION / `COUNTED_RELEASE_BOUNDED` / +12 / COMPONENT #66 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

Evidence boundary: exact publisher release SHA-1 `67e9652799f35f1fbd09968da6f400d0229f5599`, SHA-256 `b645cf8852b3453f2d7ccc10cd4b4f897edcc6f857f912042dc9f4d96c8e8bf7`; an independent local physical-JAR hash is not preserved, so no hash-match/`COUNTED_EXACT` claim is made. Structural run `34737230548`, registry run `34737352893` and Geo reachability run `34738729721` are GREEN. Durable PR #226 merged at `main@4ab4ad990d453938e67f3d2b7cfa878bbe031ef0`; exact-SHA post-merge CI #2654 / run `34738972649` GREEN; QA artifact `10311522907`. Runtime host config, terrain/protection settlement, Mowzie integration, live loot, multiplayer/reload and numerical balance remain fail-closed.

## Phase 2BQ — Ars Nouveau: Two-Way Portals 2.0.0 — componente #65 / semantic +0

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `ars_two_way_portals` | `ars_two_way_portals-2.0.0.jar` | EXACT HASH-MATCHED ARTIFACT / 25 PROVIDER CLASSES / 2 ITEMS / 3 RECIPES / 7 REQUIRED COMMON MIXINS / EXACT NEOFORGE+ARS+IMMERSIVE DEPENDENCY RANGES / ZERO SPELL-GLYPH-RITUAL-RITE-ABILITY SURFACE / `ZERO_SEMANTIC_PORTAL_INFRA` / +0 / COMPONENT #65 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

Evidence: physical SHA-1 `233846fc30667893c5f36a719da576d5eed43f5c`; CurseForge project/file `1599062 / 8515817`; NON-MERGE PR #222 exact artifact run `34735280002` GREEN with text artifact `10311071402`; durable PR #223 merge `main@bc5428b5855e4d5821d5bd901fb591a62ecf3cbe`; post-merge CI #2622 / run `34735586680` GREEN; QA artifact `10310957237`. Exact metadata targets `immersive_portals_core [6.0.7,7.0.0)`, resolving the old source-baseline mod-id uncertainty. Runtime pair lifecycle, configs, mixin application, persistence, frame/Weave behavior and optional Immersive assembled-host behavior remain fail-closed.

## Phase 2BP — SnackPirate's Aeromancy Additions 1.2.8 — componente #64 / semantic +10

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `aero_additions` | `aero_additions-1.2.8.jar` | EXACT PHYSICAL IDENTITY / EXACT OFFICIAL SOURCE PIN `ae282b32...` / 10 ACTIVE UNCONDITIONAL WIND SPELLS / 5 COMMENTED REGISTRATIONS EXCLUDED / `COUNTED_SOURCE_PINNED` / WIND+BREEZE-ROD SCROLL-FORGE ROUTE / 2 REQUIRED COMMON MIXINS / 3 PROVIDER PAYLOAD REGISTRATIONS OBSERVED / +10 / COMPONENT #64 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

### Evidence boundary

- physical SHA-1 `dee32c9fa84d6e39846608f8f77591ea56f`; physical CurseForge hash `3079423735`;
- exact official source `snackerpirater/aero-additions@ae282b32d25ad76ef8d01c637ec05566a767ae4c`;
- exact source tree `fcee08e613fbfa030f034268a0240c8693ab7f45`, recursive `truncated=false`;
- exactly ten active provider spell identities: `wind_charge`, `updraft`, `airstep`, `asphyxiate`, `feather_fall`, `wind_shield`, `airblast`, `wind_blade`, `flush`, `dash`;
- Tornado, Thunderclap, Summon Breeze, Telelink and Shapeshift are excluded because their `registerSpell(...)` lines are commented out at the audited pin;
- provider Wind school is taxonomy/support and is not counted as an eleventh semantic action;
- provider data places `minecraft:breeze_rod` in the Wind/host school-focus path; Iron's 3.16.3 source-line Scroll Forge contract supplies host-native focus-to-school/spell selection;
- provider global loot modifiers append Breeze Rod support to the Trial Chamber normal-vault reward route; Updraft Tome and Wind Sword embed already-counted spells and add zero semantic identities;
- mixin footprint: 2 required common bindings, `ServerPlayerMixin` and `ServerPacketListenerMixin`;
- observed provider network surface: protocol/version string `1.0.0` with S2C `DashParticlesPacket`, C2S `AirstepPacket` and S2C `AASyncPlayerDataPacket`; provider remains authority for its movement/state handling;
- no `src/test` subtree exists in the exact source tree;
- source build targets NeoForge `21.1.228` and Iron's `1.21.1-3.16.1`; physical pack uses NeoForge `21.1.248` and Iron's `3.16.3`; declared Iron's range `[1.21.1-3.15.0,1.21.1-4.0.0)` accepts the physical version but does not prove assembled runtime behavior;
- client/server boot, required mixin application, physical config/tag behavior, Scroll Forge path, representative casts, payload sync, persistence/reload and duplicate-processing remain fail-closed direct QA gates;
- Black Arcana does not duplicate Iron's/Aeromancy casting, mana, cooldown, projectile/effect or provider-state pipelines;
- clean-room: factual identity/registry/dependency/network/acquisition evidence only; no upstream implementation/assets/localization text copied or adapted.

Phase 2BP therefore promotes only source-pinned catalog identity/count/reachability and component closure. It does **not** create a Black Arcana Wind school, alternate mana/scroll pipeline or assembled-pack runtime compatibility PASS.

## Phase 2BO — Farmer's Spell 'n Spellbooks 1.0.5.1 — componente #63 / semantic +6

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `farmers_spell` | `farmers-spell-n-spellbook-1.0.5.1-1.21.1.jar` | EXACT PHYSICAL IDENTITY / EXACT OFFICIAL SOURCE PIN `b7cbb403...` / 6 UNCONDITIONAL GLUTTONY SPELLS / `COUNTED_SOURCE_PINNED` / HOST-NATIVE SCROLL-FORGE FOCUS ROUTE / 4 COMMON + 3 CLIENT REQUIRED MIXINS / 0 PROVIDER PAYLOAD REGISTRATIONS OBSERVED / +6 / COMPONENT #63 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

### Evidence boundary

- physical SHA-1 `f77355e029af39bbaba3854e10cc087a608351ff`; physical CurseForge hash `810347191`;
- exact official source `GLDYM/Farmers-Spell-n-Spellbook@b7cbb40316a9ccbbc2ce2b56b3023647261ce569`, signed version-bump commit `1.0.5.0-1.21.1 -> 1.0.5.1-1.21.1`;
- exact source tree `83f54cd2415b424d1fc209191f6a3f90bd919312`, recursive `truncated=false`;
- exactly six provider spell identities: `goodberry`, `phantom_loot`, `seal_coat`, `bad_apple`, `chaos_slash`, `preserve_circle`;
- provider Gluttony school is taxonomy/support and is not counted as a seventh semantic action;
- school sets `allowLooting=false`, so generic random Iron's scroll loot is not used as reachability proof;
- provider focus data contains `#minecraft:foods` and `farmers_spell:foodgeist_seasoning`; Iron's 3.16.3 source-line Scroll Forge contract supplies host-native focus-to-school/spell selection;
- no Farmer's Spell override of `allowCrafting`, `isEnabled` or `canBeCraftedBy` was found for the six spell classes;
- mixin footprint: 4 common + 3 client required bindings, default require 1;
- `NetworkHandler.registerPackets()` is empty; zero provider-owned payload registrations were observed at the exact source pin;
- no `src/test` subtree exists in the exact source tree; configured gameTest run target is not test-PASS evidence;
- exact source is ARR; clean-room factual inspection only, with no provider implementation/assets/localization copied or adapted;
- source build uses NeoForge `21.1.238` and Farmer's Delight `1.3.2`, while physical pack uses NeoForge `21.1.248` and Farmer's Delight `1.3.4`; GeckoLib is `4.9.2` on both sides by version label, but that is not runtime proof;
- client/full-pack boot, seven mixin applications, Foodgeist progression, Scroll Forge acquisition and representative execution of all six spells remain fail-closed runtime QA gates.

Phase 2BO therefore promotes only source-pinned catalog identity/count/reachability and component closure. It does **not** create a Black Arcana Gluttony school, alternate mana/scroll pipeline or runtime compatibility PASS.

## Phase 2BN — Ars Sable 1.1.2 — componente #62 / semantic +0

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `ars_sable` | `ars_sable-1.21.1-1.1.2.jar` | EXACT PHYSICAL IDENTITY / EXACT OFFICIAL SOURCE PIN `1fd83f3...` / 24 COMMON + 5 CLIENT REQUIRED MIXINS / PROTOCOL 2 + 0 PROVIDER PAYLOAD REGISTRATIONS / NO SPELL-GLYPH-RITUAL-SCHOOL-RESOURCE-ACTION REGISTRY / `ZERO_SEMANTIC_BRIDGE` / +0 / COMPONENT #62 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

### Evidence boundary

- physical Ars Sable SHA-1 `df43ad58fb9ca3b7acf7f62dc97ed75fd6da3da8`; physical Sable host SHA-1 `05f666e973d32baaaf405acb9bbed6615b909971`;
- exact official source `baileyholl/ars-sable@1fd83f3a998e3a41b5a21d0d6529140a0b0a55ba`, commit message `1.1.2`;
- exact source role is compatibility/spatial infrastructure over Ars Nouveau + Sable sublevels, not a standalone spell system;
- mixin footprint: 24 common plus 5 client bindings, all required by `ars_sable.mixins.json`;
- provider network surface: registrar protocol `2`; zero provider-owned payload registrations observed in the exact registration function; generic Ars packet helper transport exists and is not reclassified as an Ars Sable payload catalog;
- source/storage/warp/Planarium/Mob Jar/entity/pathfinding/camera/render surfaces are bridge behavior over provider-owned systems, not independent semantic spell identities;
- no provider-owned spell, glyph, ritual, school, mana/resource or independent magical action registry is established by the exact source tree;
- exact source built against Sable `1.2.2`, while physical Sable is `2.0.5`; exact source built against Ars Nouveau `5.11.7.1354`, while physical Ars is `5.13.1`; 29 required direct mixin targets keep ABI/mixin compatibility as runtime QA;
- upstream GameTests document intended Planarium/storage/tracking/warp scenarios at the source pin, but do not prove the current physical host combination;
- exact source metadata declares `LGPLv3`, while the root `LICENSE` contains The Unlicense/public-domain dedication; this conflict is recorded without inferring reuse rights;
- client/full-pack behavior, multiplayer isolation, reload/reconnect persistence, chunk/assembly lifecycle and installed-host interop remain fail-closed;
- clean-room: no upstream implementation body/assets/localization text are copied or adapted.

Phase 2BN therefore promotes only the provider-component catalog closure. It does **not** add semantic magic, create a Black Arcana spatial/sublevel runtime or certify the physical host combination as runtime-compatible.

## Phase 2BM — Ars Polymorphia 1.0.3 — componente #61 / semantic +0

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `ars_polymorphia` | `ars_polymorphia-1.0.3.jar` | EXACT PHYSICAL IDENTITY / EXACT OFFICIAL SOURCE PIN `e09b6c9...` / 5 REQUIRED MIXIN-ACCESSOR BINDINGS / PROTOCOL 1 + 1 PROVIDER SERVERBOUND UNIT PAYLOAD / NO SPELL-GLYPH-RITUAL-SCHOOL-RESOURCE-ACTION REGISTRY / `ZERO_SEMANTIC_BRIDGE` / +0 / COMPONENT #61 / CURRENT-HOST RUNTIME QA FAIL-CLOSED |

### Evidence boundary

- physical SHA-1 `8cce819e83f6360ab9aa8b44ac841511172a6a79`; physical CurseForge hash `3576413974`;
- exact official source `Vonr/Ars-Polymorphia@e09b6c9ab434ccbb3232ca47b37ca5666becfb6f`, signed commit `ver: 1.0.3`;
- exact source role is Ars Storage/Crafting Lectern ↔ Polymorph recipe-conflict adaptation, not a standalone spell system;
- mixin footprint: four common bindings plus one client binding, all under required mixin config / Java 21;
- provider network surface: registrar protocol `1` and one provider-owned play-to-server unit payload, `ars_polymorphia:reset_crafting_result`;
- server settlement re-resolves a valid recipe through the provider stack against the current Ars crafting matrix rather than accepting an arbitrary client output/recipe identity;
- no provider-owned spell, glyph, ritual, school, mana/resource or independent magical action registry is established by the exact source tree;
- exact source metadata requires dependency mod id `polymorph`, while the physical pack exposes `polymorph_plus` `1.3.1+1.21.1`; no alias/API equivalence is assumed;
- exact source built against Ars Nouveau `5.4.2.938`, while physical Ars is `5.13.1`; five required direct mixin targets keep ABI/mixin compatibility as runtime QA;
- exact source declares `minecraft_version=1.21.1` but `minecraft_version_range=[1.21,1.21.1)`; the inconsistency is recorded without silently correcting binary intent;
- client/full-pack behavior, multiplayer isolation, reload/reconnect persistence and installed-host interop remain fail-closed;
- clean-room: no upstream implementation body/assets/localization text are copied or adapted.

Phase 2BM therefore promotes only the provider-component catalog closure. It does **not** add semantic magic, create a Black Arcana recipe resolver or certify the physical host combination as runtime-compatible.

## Phase 2BL — Goety Iron 3.1 + Goety Cataclysm 1.21.1-1.8.2 — componentes #59/#60 / semantic +66

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `goetyiron` | `GoetyIron-1.21.1-NeoForge-3.1.jar` | EXACT HASH-MATCHED / 2 FOCUS + 12 DISTINCT NON-FOCUS RITUALS / UNCONDITIONAL REGISTRATION GATE / +14 / COMPONENT #59 |
| `goety_cataclysm` | `goety_cataclysm-1.21.1-1.8.2.jar` | EXACT HASH-MATCHED / 28 FOCUS + 24 DISTINCT NON-FOCUS RITUALS / UNCONDITIONAL REGISTRATION GATE / +52 / COMPONENT #60 |

Evidence: NON-MERGE PR #205 (Iron) and #206 (Cataclysm). Both audits hard-gate exact physical SHA-1, deduplicate Focus acquisition recipes and compare semantic ownership against base Goety 3.1.4. Runtime mechanics and adapters remain fail-closed.

## Phase 2BK — Ignis Soulfires: Spellbooks 1.1.0 — componente #58 / semantic +0

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `ignissoulfires_spellbooks` | `ignissoulfires_spellbooks-1.1.0.jar` | EXACT HASH-MATCHED ARTIFACT / BRIDGE_COMPAT + GEAR_LOOT_SUPPORT / 11 PROVIDER CLASSES / ARMOR MATERIAL + 5 ITEMS / NO SPELL-RITUAL-ACTION REGISTRY / ZERO_BRIDGE_INFRA / +0 SEMANTIC / COMPONENT #58 |

Evidence: physical/audit SHA-1 `dcde77db35b6de3562b4e6de0025746eaf68f119`; CurseForge project/file `1572171 / 8620663`; NON-MERGE PR #203; audit HEAD `ed807b77345cde1803767d804e26ea972c41d964`; run `34688273425` GREEN; text-only artifact `10296406134`, digest `sha256:5e96a319aea648aadf2c70bdf9b870a26a9503068307befc8a9972bb7b1cd52e`. ARR JAR not redistributed. Runtime gear values/ABI and any Black Arcana adapter remain fail-closed.

## Phase 2BH — Goety 3.1.4 — componente #57 canônico

Exact evidence PR #197 closes **123 Focus + 238 non-Focus rituals = +361 semantic objects**. Accepted run/artifact pairs: `34670150370/10290083272`, `34670458172/10290222369`, `34670556329/10290527131`, `34670758163/10289884505`. Durable PR #198 clean HEAD `d75f82a23b5c977ccc8ec84813bf89c928ffc0ab` passed CI #2523; squash merge `4fcc40aaf8149b5511dbd882a5616ee5240cd640` passed exact-SHA post-merge CI #2524. Canonical QA artifact: `10291461067`, SHA-256 `4f2ccf8be11cdba348c7cd0bdc64e595f6b101257b2b99f80fbe5542fae41ada`. Canonical totals are **1249 / 57/100**.

## Phase 2BG — Leyline Spellbooks 1.0.3 — componente #56 canônico

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `leylines` | `leylines-1.0.3.jar` | EXACT PHYSICAL / EXACT CURSEFORGE FILE / EXACT HASH-MATCHED ARTIFACT AUDIT / 14 UNCONDITIONAL REGISTERED SPELL IDENTITIES / NO PROVIDER-SPECIFIC SPELL LOCK OBSERVED / GENERIC HOST CONFIG QA SEPARATE / +14 SEMANTIC MAGICS / #56 CANONICAL / POST-MERGE CI #2504 GREEN |

Evidence: non-merge PR #194; primary `34666436710 / 10289437099`; reachability `34666652534 / 10289292617`; school/loot gate `34667641655 / 10289184487`; exact Iron's 3.16.3 host source `e4056af90302d37eb1739f5ff05020b020e6e252`; durable PR #195 clean HEAD `a9d7b55044230bbb011f7233ffd75d9a8321489b` / CI #2503 GREEN; squash merge `88f042f68429ff920314a7ec3a6923369edc93fd` / post-merge CI #2504 GREEN. Canonical totals are **888 / 56/100**.

## Phase 2BF — Somake Spells 1.0.8-fix — exact registry, sem novo componente

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `somakespells` | `somakespells-1.0.8-1.21.1-fix.jar` | EXACT PHYSICAL / EXACT CURSEFORGE FILE / EXACT HASH-MATCHED ARTIFACT AUDIT / 67 CURRENT REGISTERED SPELL IDENTITIES UNDER PHYSICAL OPTIONAL SET / EFFECTIVE COMMON CONFIG + SURVIVAL REACHABILITY CONDITIONAL / +0 STRICT SEMANTIC DELTA / 55/100 UNCHANGED |

### Evidence boundary

- physical/audit SHA-1 `b0ad94c1504709662bee2d08700375ccecbb5ec7`;
- CurseForge project/file `1461634 / 8417850`;
- isolated non-merge evidence PR #191; initial exact-registry run `34659320633`, reachability run `34664093646`, targeted gate run `34664411845`;
- durable PR #192: clean HEAD `85b15aec9faf395cef5460d06a17be58ccd16af8` / CI #2490 GREEN; squash merge `cc4cfc1d740f7714188e25a3586d8b43bb5eb969` / post-merge CI #2491 GREEN;
- exact registry: 67 typed fields, 67 unique registration IDs, 67 provider `*Spell` classes;
- 61 unconditional registrations; three require `mowziesmobs`; three require `iss_magicfromtheeast`; both mod IDs are in the physical pack, so all 67 registry identities are current for this provider set;
- `enableSpellLockSystem` is COMMON at `somakespells/general/common.toml`, code-default `false`; actual deployed value is not available in authoritative materials;
- complete per-object survival acquisition/reachability, T.O Aqua runtime ownership and supported adapter/API seams remain open/fail-closed;
- ARR clean-room: no implementation/source reconstruction/assets/text are copied or adapted.

This closes the old `over 50 / registry unknown` blocker but does not satisfy the ledger's player-reachability gate. Somake is not component #56 and contributes +0 until the effective config and survival path are closed strongly enough.

## Phase 2BE — Cataclysm: Spellbooks 1.1.13 — componente #55 canônico

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `cataclysm_spellbooks` | `cataclysm_spellbooks-1.1.13-1.21.jar` | EXACT PHYSICAL / EXACT CURSEFORGE FILE / EXACT HASH-MATCHED ARTIFACT AUDIT / 59 REGISTERED SPELL IDENTITIES / 10 TRANSLATION-ONLY ROOT KEYS EXCLUDED / +59 SEMANTIC MAGICS / #55 CANONICAL / POST-MERGE CI #2484 ATTEMPT 2 GREEN |

### Evidence boundary

- physical SHA-1 `4af8348cc77bbff2ab7057c1fac26a5ab0a5b6a2`;
- CurseForge project/file `1099461 / 8792628`;
- isolated non-merge PR #188 primary run/artifact `34656614109 / 10285687158`;
- constructor-ID disambiguation run/artifact `34656814496 / 10285756485`;
- exact registry: 59 `Supplier<AbstractSpell>` fields, 59 `registerSpell` calls, 59 class instantiations, 0 conditional branches;
- exact group distribution: 7 Abyssal, 4 Ender, 1 Evocation, 5 Holy, 11 Fire, 5 Ice, 4 Nature, 22 Technomancy;
- ten extra root localization keys are unregistered and excluded;
- publisher generic/current 65-spell scale is not substituted for physical 1.1.13;
- no upstream implementation/assets copied or adapted; balance/acquisition/runtime/API seams remain fail-closed where not separately proven.

## Phase 2BD — Alshanex's Familiars 4.0.3 — componente #54

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `alshanex_familiars` | `alshanex_familiars-1.21.1_v4.0.3.jar` | EXACT PHYSICAL / EXACT CURSEFORGE FILE / EXACT HASH-MATCHED ARTIFACT AUDIT / 7 SPELLS + 11 RITUALS / +18 SEMANTIC MAGICS / #54 |

### Evidence boundary

- physical SHA-1 `e5051c2385a426d05bf203ba8081a23d891f6686`;
- CurseForge project/file `1171602 / 8675568`;
- isolated audit run/job `34649305941 / 103427464735` materialized the exact Curse Maven artifact and required hash equality;
- exact spell inventory: 7 unconditional provider registry assignments/calls mapped to current IDs;
- exact ritual inventory: 11 packaged resources of custom type `alshanex_familiars:ritual_recipe`;
- Sound/Melodic ownership stays with Tunes n' Tomes; borrowed Iron's casts/familiar AI do not create duplicate semantic objects;
- no upstream implementation/assets copied or adapted; runtime/API/ownership adapter seams remain fail-closed.

## Phase 2BJ — Gaze 1.1.7.1 — exact artifact, semantic +1, component still open

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `gaze` | `gaze-1.1.7.1.jar` | EXACT HASH-MATCHED ARTIFACT / 1 GAZE-OWNED IRON'S SPELL COUNTED / 26 PLAYER-FACING SPIRIT RITES CONFIG-CONDITIONAL / 2 GEAS + 8 RUNES METRIC-EXCLUDED / +1 SEMANTIC / 57/100 UNCHANGED |

### Evidence boundary

- physical/audit SHA-1 `a8cb3190bde157f78160ce65c202ce2d47fb2041`;
- CurseForge project/file `1273454 / 7261638`;
- Modrinth project/version `NlvaJ5WE / od4ltbRo`;
- isolated NON-MERGE PR #201, exact audit HEAD `2f4ff6536663b1c629a6a5ea92416765bea17b1e`;
- final evidence run `34676660467`, artifact `10292013626`, digest `sha256:fb69f353b672f7c8ec7b470c454d24d1c3110cb996a250076a16d2b053f23f71`;
- exact registry/progression evidence: 26 player-facing Gaze Spirit Rites, 2 Geas effect types, 8 rune items, 1 Gaze-owned Iron's spell (Soulward Shield);
- physical `irons_spellbooks` 3.16.3 satisfies the optional provider gate for Soulward Shield;
- exact COMMON `disableGazeRites` gate suppresses the rite registry when true; deployed value unavailable, so the 26 Rites remain conditional;
- ARR clean-room: no implementation bodies/assets/text copied or adapted.

Gaze therefore contributes **+1** to the strict semantic numerator, producing **1250**, but remains an open provider component and does not create component #58. The next actionable provider with materially new exact evidence should be pursued before repeating config-blocked Gaze/NEG work.

## Phase 2AY — GTBC's SpellLib 2.2.0 — canonical #53

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `gtbcs_spell_lib` | `gtbcs_spell_lib-2.2.0-1.21.1.jar` | EXACT PHYSICAL / EXACT PUBLISHER RELEASE / SHARED LIBRARY+API INFRASTRUCTURE / 0 INDEPENDENT SEMANTIC SPELLS / #53 CANONICAL / POST-MERGE CI GREEN |

### Evidence boundary

- physical version `2.2.0`, SHA-1 `36cce8ab3117e89ae992a84a566d596709db2ffe`;
- clean-room hash-only PR #568, HEAD `5c80949df8b0fb0a2a0075296e3fcde6389f4718`, run `37175197430` proves CurseForge File `8824651` exactly matches the physical SHA-1; publisher SHA-256 `a2a020b85abe9e5ad2ce9e760db57e9c79aa57cf6dae56bbfd4eb0ed5d5928f9`, `308,353` bytes; superseded run #1 archive/bytecode inspection is inadmissible and not used;
- CurseForge project/file `1194714 / 8824651`;
- publisher defines SpellLib as shared library/API infrastructure with no standalone gameplay of its own;
- 2.2.0 publisher delta adds Healing Received, Damage Taken and Summon Health attributes;
- reusable `AdvancedSpell`, imbuement, Curio, trade, particle and summon surfaces are infrastructure, not proof of provider-owned spell identities;
- no JAR decompilation or copied implementation/assets; unsupported internal signatures remain fail-closed.

### Authority boundary

GTBC's SpellLib owns only its library facilities. Concrete spell identities and cast settlement remain owned by the consuming spell providers/Iron's substrate as applicable. Black Arcana does not create a second spell registry, mana ledger or cast settlement because a library exposes reusable machinery.

## Semantic correction — Werewolves Leap

Exact source authority: `TeamLapen/Werewolves@b72635b3e014e406b25bb79adb9d340f7443660b`.

The earlier ledger exclusion is superseded because source establishes the complete player path:

- `ModSkills.LEAP` is an `ActionSkill` bound to `ModActions.LEAP`;
- `SURVIVAL31` is constructed with `ModSkills.LEAP`;
- `SkillTreeProvider` connects `SURVIVAL31` into `werewolf_level`;
- generated configured tree contains the node;
- client Leap input reaches a dedicated server packet enum/action;
- server delegates to Werewolves/Vampirism action authority.

See [`SEMANTIC-MAGIC-DELTA-WEREWOLVES-LEAP.md`](./SEMANTIC-MAGIC-DELTA-WEREWOLVES-LEAP.md). This changes only the semantic count, not provider-component coverage.

## Phase 2AX — FamiliarsLib 1.7.1 — canonical #52

| Mod ID | Artefato físico | Estado |
|---|---|---|
| `familiarslib` | `familiarslib-1.21.1-1.7.1.jar` | EXACT PHYSICAL / EXACT PUBLISHER FILE / RELEASE-CORRELATED OFFICIAL SOURCE / FAMILIAR FRAMEWORK + ATTACHMENT + NETWORK AUTHORITY / IRON'S SPELL CLASSIFICATION CONSUMER / SOUND CONTENT REMOVED IN 1.7 / 0 INDEPENDENT SEMANTIC SPELLS / #52 CANONICAL / POST-MERGE CI GREEN |

### Evidence boundary

- physical runtime `1.21.1-1.7`, mod id `familiarslib`, SHA-1 `7fa3f3116e35c12456425ae195924ced33fcc2eb`;
- CurseForge project/file `1316458 / 8059464`, release 2026-05-08, release, NeoForge / Minecraft 1.21.1;
- official source repository `Alshanex/FamiliarsLib`;
- strongest release-correlated source commit `56561e7fd474fbd5c5166c1ac96f235faae156ab`, same date and matching familiar-bed bug-fix intent;
- correlated source tree `9d39b4751b9e52874f66cf2187afab239d00b251`, recursive `truncated=false`;
- source metadata: MC 1.21.1, NeoForge development baseline 21.1.90, Iron's `1.21.1-3.15.5`, Curios 9.2.2, mod version `1.21.1-1.7`;
- no release tag or reproducible-build proof was established, so source↔installed-JAR exactness remains unproven.

### Runtime and authority boundary

FamiliarsLib demonstrably owns framework surfaces for familiars rather than a standalone player spell catalog:

- serializable `player_familiar_data` attachment;
- familiar data/lifecycle, beds and storage;
- familiar summon/selection/release/movement/storage/sync networking;
- `PayloadHandler` registers 17 optional handlers: 9 play-to-server and 8 play-to-client;
- spellcasting familiar base classes and familiar-spellbook/school interoperability;
- Iron's spell classification tags under `data/familiarslib/tags/irons_spellbooks/spells/**`.

The complete release-correlated tree has no provider-owned spell registry and no `data/familiarslib/spells/**` content. The Iron's tag files reference/classify spells owned by the external spell provider and count as **zero new semantic magics**.

The Modrinth 1.7 changelog explicitly says Sound-school content was removed and moved to Tunes 'n Tomes. Do not count older FamiliarsLib Sound-school prose as current 1.7.x content.

### Black Arcana / Stage 07.07 boundary

No automatic FamiliarsLib bridge is created. The BA noetic runtime remains server-authoritative and revalidates through its canonical familiar-ownership boundary. A FamiliarsLib entity cannot be admitted merely because it is a familiar, tameable, spellcasting pet or nearby entity.

Provider-specific ownership integration remains **fail-closed** until a current exact-version seam is proven and deliberately adapted. The catalog evidence identifies provider-owned familiar state, but source↔physical exactness and a stable ownership contract are not closed strongly enough to promote a runtime adapter.

### License / clean-room

FamiliarsLib license evidence conflicts across source/publisher surfaces. No reuse conclusion is inferred. GTBC's SpellLib is likewise treated conservatively for factual publisher/physical evidence. Read-only factual audit only; no code/assets/text copied or adapted.

## Immediate predecessors

| Component | Phase / PR | Provider | Estado |
|---:|---|---|---|
| 67 | 2BT / #239 + shared reconciliation | `vampire_spells_addon` | SOURCE-PINNED `ZERO_BRIDGE_INFRA`; +0 semântico; durable merge `main@1c509180...`; exact post-merge CI run `34795795283` GREEN; component #67 promovido por esta reconciliação; runtime bridge QA fail-closed |
| 66 | 2BR / #226 | `gtbcs_geomancy_plus` | EVIDÊNCIA DURÁVEL em `main@4ab4ad99...`; +12 `COUNTED_RELEASE_BOUNDED`; 10 Geo + 2 Holy; registry/reachability auditados; post-merge CI #2654 GREEN; promovido por esta reconciliação; runtime host QA fail-closed |
| 65 | 2BQ / #223 | `ars_two_way_portals` | CANÔNICO em `main@bc5428b5...`; `ZERO_SEMANTIC_PORTAL_INFRA`; +0 semântico; exact-artifact; post-merge CI #2622 GREEN; runtime host QA fail-closed |
| 64 | 2BP / #219 | `aero_additions` | CANÔNICO em `main@84e9635b...`; +10 `COUNTED_SOURCE_PINNED`; evidence post-merge CI #2578 GREEN; runtime host QA fail-closed |
| 63 | 2BO / #214 | `farmers_spell` | CANÔNICO em `main@34a5fd49...`; +6 `COUNTED_SOURCE_PINNED`; post-merge CI #2565 GREEN; runtime host QA fail-closed |
| 62 | 2BN / #212 | `ars_sable` | CANÔNICO em `main@c1c422b5...`; `ZERO_SEMANTIC_BRIDGE`; +0 semântico; exact-source; post-merge CI #2554 GREEN; runtime host QA fail-closed |
| 61 | 2BM / #210 | `ars_polymorphia` | CANÔNICO em `main@f2cdfe7b...`; `ZERO_SEMANTIC_BRIDGE`; +0 semântico; exact-source; post-merge CI #2544 GREEN; runtime host QA fail-closed |
| 60 | 2BL / #207 | `goety_cataclysm` | CANÔNICO; +52 semânticos; exact-artifact; fechamento durável em `main@d41fe957...`; validação final preservada por `main@43e343df...` / CI #2540 GREEN |
| 59 | 2BL / #207 | `goetyiron` | CANÔNICO; +14 semânticos; exact-artifact; fechamento durável em `main@d41fe957...`; validação final preservada por `main@43e343df...` / CI #2540 GREEN |
| 58 | 2BK / #204 | `ignissoulfires_spellbooks` | CANÔNICO; `ZERO_BRIDGE_INFRA`; +0 semântico; exact-SHA post-merge CI #2534 GREEN |
| 57 | 2BH / #198 | `goety` | CANÔNICO em `main@4fcc40aa...`; +361 semânticos; CI pós-merge #2524 GREEN |
| 56 | 2BG / #195 | `leylines` | CANÔNICO em `main@88f042f...`; +14 semânticos; CI pós-merge #2504 GREEN |
| 55 | 2BE / #189 | `cataclysm_spellbooks` | CANÔNICO em `main@cce7f517...`; HEAD auditado CI #2483 GREEN; CI pós-merge #2484 attempt 2 GREEN |
| 54 | 2BD / #186 | `alshanex_familiars` | CANÔNICO em `main@95ec538f...`; HEAD auditado CI #2464 GREEN; CI pós-merge #2465 GREEN |
| 53 | 2AY / #175 | `gtbcs_spell_lib` | CANÔNICO em `main@9a4e1cd...`; CI pós-merge #2421 GREEN |
| 52 | 2AX / #166 | `familiarslib` | CANÔNICO em `main@4238275...`; CI pós-merge #2337 GREEN |
| 51 | 2AW / #161 | `apotheoticcreation` | CANÔNICO; ver nota histórica de GameTest no coverage/checkpoint |
| 50 | 2AV / #160 | `apotheosis` | CANÔNICO |
| 49 | 2AU / #158 | `apothic_enchanting` | CANÔNICO |

## Próxima seleção — histórico supersedido

A seleção operacional corrente está no **Override corrente — 2026-10-06** no topo deste arquivo e em [`CONDITIONAL-PROVIDER-CLOSURE.md`](./CONDITIONAL-PROVIDER-CLOSURE.md).

Os registros abaixo foram usados por checkpoints anteriores e permanecem apenas como provenance. Não reiniciar Phase 2BF/2BG/2BH/2BL/2BM/2BN/2BO/2BP/2BQ/2BR/2BT nem antigas auditorias de Traveloptics/Deeper a partir de branches históricas.

No estado corrente:

- **Traveloptics** e **Deeper and Darker** são os únicos diretórios ⚠️ e estão **PARKED até existir evidência física/runtime/provenance nova**;
- Not Enough Glyphs **4.6.2**, Gaze 1.1.7.1, Somake Spells 1.0.9 e as demais rotas de config/reachability de providers ✅ devem seguir exclusivamente seus checklists atuais;
- defaults de provider, publisher prose, creative/command access ou branches preparatórias não substituem estado implantado;
- se uma rota exigir material externo não disponível, registrar a pendência e escolher outro blocker que tenha evidência nova.

O checkpoint histórico desta seção fechou em **1344 objetos semânticos mínimos / 67 de 100 componentes**. A autoridade corrente é **1849 strict**, com denominador técnico global `PENDING REBASE`.

## Regras

- presença/versão vêm da modlist/JAR atual;
- source-version correlation não implica JAR reproducibility;
- framework/library não vira spell provider;
- tag de spell externo não conta como spell novo;
- histórico Sound anterior à linha atual não conta no provider que deixou de possuí-lo;
- componente fechado não altera automaticamente a contagem semântica de magias;
- provider action reachability deve ser provada por registry/tree/input ou mecanismo equivalente, não por aparência de UI;
- familiar ownership precisa de seam provider-native comprovado;
- cliente envia intenção, nunca ownership authority;
- integração sem seam seguro e exato permanece fail-closed;
- Phase 3 permanece bloqueada até o catálogo provar lacunas reais e a cobertura semântica ser reconstruível.
