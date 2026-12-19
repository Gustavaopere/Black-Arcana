# Catálogo Global de Magias e Sistemas Sobrenaturais — Black Arcana

## 38ª prova binária estática — Monsters & Spellbooks 0.0.16.3 (21/10/2026)

**✅ 38/39 providers (97,44%) exatos na campanha fixa de identidades compiladas; ⚠️ 1/39 condicionado (Aeromancy Additions 1.2.8).** A [auditoria exata Java 21 #39668594072](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39668594072), reproduzida [#39669169025](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39669169025) e aprovada após merge no [#39670154524](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39670154524), confrontou o **SHA-1 `b3aa89fd081bf4bfaf8d0f4380bcdc393c66ab0e`** com o JAR publicado e o registro físico sibling: **98/98** `Supplier` fields, chamadas compiladas de registro, classes e `monsterspellbooks:*` IDs únicos. **Importante:** `monsterspellbooks` é o `modId` NeoForge observado (17 caracteres), enquanto o nome do arquivo é `monstersspellbooks-0.0.16.3.jar` (18 letras no stem); a identificação física vem da paridade do hash, não da igualdade desses nomes. A prova é **somente de identidade estática**, sem comprovação de registro carregado, custos, cooldown, SchoolType em runtime, acesso/uso de cada magia, Survival ou hook para RPG perks. Os **98 objetos já constavam do catálogo**: +0 novos IDs. Totais mínimos permanecem **≥1.856 global / ≥1.854 em escopo**, universo global aberto (**—%**). O recorte anterior 37/39 permanece como histórico.


## Revisão do total global e da campanha binária — 21/10/2026

O mínimo canônico é **≥1.856 global / ≥1.854 escopo**: Requiem 0.1.7 não inclui `ess_requiem:gong` no registro compilado ([#38655251099](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38655251099)); o checkpoint **1.857/1.855** abaixo é histórico. A campanha física de **39 providers selecionados** passa a **37/39** provas exatas por Werewolves e Bloodlines (duas provas antigas reproduzidas no PR #868), 2 condicionados: Monsters & Spellbooks e Aeromancy Additions. Denominador universal aberto (—%); +0 novas identidades. [Matriz atualizada](REVALIDACAO-BINARIA-39-PROVIDERS-2026-10-08.md).


## Reliquified Ars Nouveau 0.8.1 — vigésima quinta prova binária, 2026-10-13

**Vigésima quinta prova binária (2026-10-13):** [Reliquified Ars Nouveau 0.8.1](../providers/✅-reliquified-ars-nouveau/EXACT-BINARY-RELIC-ABILITIES-0.8.1.md), [Java21 #38461801129](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38461801129) **SUCCESS**. CurseForge `8104341`, JAR **1183912 bytes**, SHA-1 `4be1f4b0fd7fbec6618596e2e7c3705db88a7579` idêntico ao físico. Exatamente **19 itens** `DeferredRegister<Item>` e **19 habilidades principais** `AbilityTemplate.builder` em classes únicas, sem desvio no registro. **25/39 exatos / 14/39 pendentes**, +0 raízes, mínimos **1857 global / 1855 escopo** preservados. Subabilities não são novos spells Ars; gameplay/loot/Survival ⚠️.


## Waystones 21.1.45 — vigésima quarta prova física, 2026-10-13

**Vigésima quarta prova binária (2026-10-13):** [Waystones 21.1.45](../providers/✅-waystones/EXACT-BINARY-ACTIONS-21.1.45.md), [Java21 #38460510230](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38460510230) **SUCCESS**. CurseForge file `8873000`, JAR **1219809 bytes**, SHA-1 `6ec1a176a102212db4f6391886db52ed103c830f` = físico #564. Três ações mágicas provider-native: teleport (`WaystonesAPI.tryTeleportAsync`), portal (`WarpPortalManager.spawnPortal`) e vínculo Twinbound (`TwinboundFeatherLinksComponent.with`). Ativação, binding Blank Scroll e attunement Warp Plate são preparações excluídas. **24/39 exatos / 15/39 pendentes**, **+0** raízes, mínimos **1857 global / 1855 escopo** inalterados. Não são spells Iron's; runtime/config/Survival ⚠️.


## Companions! 1.3.4 — vigésima terceira prova física, 2026-10-13

**Vigésima terceira prova binária (2026-10-13):** [Companions! 1.3.4](../providers/✅-companions/EXACT-BINARY-MAGIC-BOOKS-1.3.4.md), [Java21 #38458161666](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38458161666) **SUCCESS**. Publisher CurseForge file `8857294`, **7189704 bytes**, SHA-1 `23f6e4f27a457a8d016412e495e417c0b36fdcc1` = modlist física #104. `CompanionsItems.ITEMS` registra **9** nomes `companions:book_*` via `ResourceRegistry<Item>`, cada um com factory compilada para uma subclasse `AbstractMagicBook`; zero branches nesse bloco. Não são spells Iron's, Soul Mage reutiliza os nove. Campanha **23/39 exatos / 16/39 pendentes**, +0 raízes semânticas, mínimos **1857 global / 1855 escopo** inalterados. Runtime/KnightLib/Survival ⚠️.


## Discerning The Eldritch 1.4.4 — vigésima segunda prova binária, 2026-10-13

**Vigésima segunda prova binária (2026-10-13):** [Discerning The Eldritch 1.4.4-1.21](../providers/✅-discerning-the-eldritch/EXACT-BINARY-SPELLS-1.4.4-1.21.md), [Java21 #38455449207](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38455449207) **SUCCESS**. CurseForge `8816497`, JAR **22098930 bytes**, SHA-1 `cf35c225aced23b705d1e0fd1bc5c62d96540e0c` = físico #220. `DiscerningTheEldritch → SpellRegistries`: **22** registros estáticos incondicionais e IDs únicos, com 9 Eldritch / 1 Blood / 2 Evocation / 2 Fire / 1 Holy / 2 Ice / 5 Ritual. `glacial_edge` é Glacial Cleave publicado; Exorcism consta no registry mas default Insanity é off; 5 Ritual são spells DTE. **22/39 exatos / 17/39 pendentes**, **+0** raízes, mínimos **1857 global / 1855 escopo** inalterados. Runtime/config/Survival ⚠️.


## Legendary Spellbooks 0.3.2 — vigésima primeira prova binária, 2026-10-13

**Vigésima primeira prova binária (2026-10-13):** [Legendary Spellbooks 0.3.2](../providers/✅-legendary-spellbooks/EXACT-BINARY-SPELLS-0.3.2.md), [Java 21 #38453654179](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38453654179) **SUCCESS**. CurseForge file `8255715`, JAR **510127 bytes**, SHA-1 `bda5b1fbe50ad834a6a76ad36789743c1057ebf5` = modlist física #372. `LegendarySpellbooks → LSSpellRegistry.register`, exatamente **30** chamadas incondicionais, **30** IDs binários distintos, 9 Annihilation / 3 Blood / 1 Evocation / 3 Fire / 2 Ice / 9 Lightning / 3 Nature. `PossessedFallingSoulBladeSpell` ausente do registry; +0 raízes, mínimos **1857 global / 1855 escopo** inalterados. Campanha **21/39 exatos / 18/39 pendentes**; runtime Iron's 3.16.3, Legendary Monsters 2.2.2 e Survival ⚠️.


## ISS: Magic From The East 1.1.5 — vigésima prova binária, 2026-10-13

**Vigésima prova binária (2026-10-13):** [ISS: Magic From The East 1.1.5](../providers/✅-iss-magic-from-the-east/EXACT-BINARY-SPELLS-1.1.5.md), [Java 21 #38449995162](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38449995162) **SUCCESS**. Publisher CurseForge `7385201`, **1680780 bytes**, SHA-1 `e3552ea6b7b32b843c48bf0d857237d4b7129ab0` = modlist física #346. `ISS_MagicFromTheEast → MFTESpellRegistries`: **22** chamadas incondicionais no `DeferredRegister<AbstractSpell>`, **11 Symmetry + 11 Spirit**, IDs/classes e escolas default provados individualmente; `Nephrite Slash` único registro, `Nephrite Splash` alias de release, não soma nova magia. **20/39 exatos / 19/39 pendentes**, **+0** raízes semânticas, mínimos **1857 global / 1855 escopo** inalterados. Iron's 3.16.3, configurações, casting e Survival ⚠️.


## Tunes n' Tomes 1.1.0-HOTFIX — décima nona prova binária, 2026-10-13

[Java 21 #38445001328](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38445001328) confirmou [16/16 spell IDs físicos](../providers/✅-tunes-n-tomes/EXACT-BINARY-SPELLS-1.1.0-HOTFIX.md), JAR CurseForge `8370271` de **21.903.598 bytes** e SHA-1 `6cac45631ea63577f8eeeab454e1df0ce8f78386` igual à modlist. `TSpellRegistry`: 16 registros incondicionais, classes e suffixes compilados. **19/39 exatos / 20/39 pendentes**, **+0** raízes; mínimo estrito **1857 global / 1855 escopo** inalterado. Resonance/Segno, Encore, Iron's 3.16.3, config/Survival ⚠️.


## Ypsilon Fundamental Principles 1.1.7.1 — décima oitava prova binária, 2026-10-13

[Java21 #38436717443](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38436717443) confirma [15/15 spell IDs no JAR físico](../providers/✅-ypsilons-fundamentalism/EXACT-BINARY-SPELLS-1.1.7.1.md), file `8558503`, 858749 bytes SHA-1 `a2855c253202a8fcc2925fcf5b1bf86d64fbe4da` igual ao registro da modlist; `StealSummonSpell` não inscrito. Principles 13 não geram cast/raízes extras. **18/39 exatos / 21/39 pendentes**, +0 raízes, mínimos **1857 global / 1855 escopo** inalterados. XP, configs e Survival ⚠️.


## Fire's Ender Expansion 2.4.1 — décima sétima prova binária, 2026-10-13

[Auditoria Java 21 #38434192044](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38434192044) confirmou [11 IDs exatos de spells do JAR físico](../providers/✅-fires-ender-expansion/EXACT-BINARY-SPELLS-2.4.1.md), CurseForge `8167304`, 2442013 bytes SHA-1 `da87a4a0c926dd75236766584cddbae69c6aeff7` igual à modlist. Os objetos estavam contabilizados; **+0** raízes novas. **17/39 exatos / 22/39 pendentes**, mínimos **1857 global / 1855 escopo** inalterados. Config/host Iron's, domains e Survival ⚠️.


## Aeromancy Additions 1.2.8 — prova binária no publicador, gate de SHA físico, 2026-10-13

[Java 21 #38431639191](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38431639191) comprovou [10/10 IDs no arquivo oficial de publicação](../providers/✅-aeromancy-additions/EXACT-PUBLISHER-SPELLS-1.2.8-PHYSICAL-SHA-BLOCKED.md), com cinco candidatos não inscritos. O registro legado de hash físico tem **35 caracteres** e não valida paridade. Portanto o provider segue `COUNTED_SOURCE_PINNED` e **⚠️ condicionado**, sem avançar a `COUNTED_EXACT`: **16/39** exatos/**23/39** pendentes, +0 novas raízes, mínimos **1857 global / 1855 escopo** inalterados. Validar SHA do JAR realmente instalado e configurações/Survival antes de qualquer promoção.


## IronSable 1.2.0 — décima sexta prova binária, 2026-10-13

[Java 21 #38408009738](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38408009738) verificou [7 registros exatos de spells](../providers/✅-ironsable/EXACT-BINARY-SPELLS-1.2.0.md) no JAR oficial físico `6ea9ce03144ec741a1e8d322f06985366d9ecc9e` 130973 bytes; schools defaults binários e conditional Wind fallback identificados, **10 overlays** não aumentam a contagem de magias. **16/39 exatos / 23/39 pendentes**, +0 raízes; mínimos **1857 global / 1855 escopo** inalterados. Casting real, physics Sable, mana/config e Survival ⚠️. Checkpoints anteriores abaixo são históricos.


## Ars Elemental 0.7.10.1 — décima quinta prova binária, 2026-10-13

[Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682) confirmou [39 glifos de produção e 8 rituais exatos](../providers/✅-ars-elemental/EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md) (JAR official 8399862 SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`, 2260550 bytes, igual à modlist física); `MethodCarianPhalanx` fica fora do registro de produção. **15/39 exatos / 24/39 pendentes**, **+0** objetos semânticos, mínimos **1857 global / 1855 escopo** sem alteração. Casting, Source/mana, config, gameplay e Survival ⚠️. Checkpoints anteriores abaixo são históricos.


## Ars Zero 2.0.2 — décima quarta prova binária, 2026-10-13

[Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242) demonstrou [22 registries de glyph no JAR físico](../providers/✅-ars-zero/EXACT-BINARY-GLYPHS-2.0.2.md): 18 próprios únicos (6 identificados agora) + 4 variantes copied optional. **14/39** provas exatas, **25/39** pendentes; +6 raízes; mínimos **1857 global / 1855 escopo**, denominador final ainda aberto. Runtime e Survival ⚠️; checkpoints anteriores são históricos.


## Ars Technica 2.7.6 — décima terceira prova binária, 2026-10-13

[Java 21 #38342392322](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38342392322) confirmou o [JAR oficial e 11 glifos estáticos](../providers/✅-ars-technica/EXACT-BINARY-GLYPHS-2.7.6.md), SHA-1 físico `adb2641d538375f6eff6a22f0196bb330ab0b171`, bootstrap e namespaces. **13/39 exatos / 26/39 pendentes**, +0 novas, mínimos 1851/1849; runtime Create/Ars, config e Survival ⚠️. Checkpoints anteriores históricos.


## Ars Controle 1.6.16 — décima segunda prova binária, 2026-10-13

[Java 21 #38339934100](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38339934100) confirmou o [JAR oficial e nove glyphs estáticos](../providers/✅-ars-controle/EXACT-BINARY-GLYPHS-1.6.16.md), SHA-1 físico `795567371450debec83fe634fd0114c295f7da5a`, bootstrap e host-prefix. **12/39 exatos / 27/39 pendentes**, +0 novas, mínimos 1851/1849; runtime, config, Survival ⚠️. Checkpoints anteriores históricos.


> **Estado auditado em 2026-10-09.** Referências: `Black-Arcana/main@a131ca1d1bc00049178977b3d60ff3ee017d7194`, modlist física certificada `neoforge-rpg-skilltree@de80b186357cad20ba5b81892a8682777e96e35a`. Este índice é uma visão agregada da árvore e não uma nova extração física de registries.

## Ars 'n' Spells 3.3.4 — décima primeira prova binária, 2026-10-12

O [JAR auditado](../providers/✅-ars-n-spells/EXACT-BINARY-RITUALS-3.3.4.md) ([run #38336011675](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38336011675)) confirma SHA-1 físico/publisher, cinco rituais `ars_n_spells:*` estáticos, um incondicional e quatro sob gate Iron's, além de oito proxies de transporte `ars_cross_1..8` que não criam capacidades independentes. **11/39 exatos / 28/39 pendentes**, +0 semânticas, mínimos **1851/1849**; runtime/payment/Survival ⚠️.

## Farmer's Spell 'n Spellbooks 1.0.7.1 — décima prova binária, 2026-12-19

A [prova física 8/8](../providers/✅-farmers-spell/EXACT-BINARY-SPELLS-1.0.7.1.md) ([run #38334052069](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38334052069) — auditoria 1.0.5.1 histórica) verificou JAR físico `farmers-spell-n-spellbook-1.0.7.1-1.21.1.jar`, **5 660 012 bytes**, SHA-1 `CE0AB69210E38DA89AABC6F1A0993C6526B30517`, `ModSpells` com oito inscrições `DeferredRegister` estáticas sem branches, bootstrap em `FarmersSpell` e as oito classes. `BerserkCleaverSpell` não é a nona magia do JAR. **8/8 spells COUNTED_EXACT** (1.0.5.1: seis + 1.0.7.1: +2 white_case_bloom/pan); config, magias no runtime, Alchemist Pot/cooking e Survival `NOT_TESTED`.

## GTBC's Geomancy Plus 1.1.0 — nona prova binária, 2026-10-12

[Auditoria física exata](../providers/✅-gtbcs-geomancy-plus/EXACT-BINARY-SPELLS-1.1.0-1.21.1.md), [run #38332395627](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38332395627): doze `gtbcs_geomancy_plus:*` no `GGSpells`, SHA-1 publisher/modlist igual, bootstrap do entrypoint confirmado, `EarthshatterSpell` fora da registry. **9/39 exatos / 30/39 pendentes**, +0 novas; mínimos 1851/1849, gameplay/Survival ⚠️.

## Deeper & Darker Spellbooks 1.3.3 Version B — oitava prova binária, 2026-10-12

[Auditoria exata](../providers/✅-deeper-and-darker-spellbooks/EXACT-BINARY-SUMMONS-1.3.3-VER-B.md) ([run #38329132941](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38329132941)) confirmou quatro identidades estáticas `darkermagic:*`, SHA-1 de JAR físico/publicador idêntico e bootstrap. O registrador foi movido de pacote em relação ao source 1.3.0. **8/39 exatos / 31/39 pendentes**, +0 novas; mínimos **1851/1849**. Nenhum PASS de gameplay/Survival.

## Backported Spellbooks 0.1.2 — sétima prova binária, 2026-10-12

A [prova do JAR exato](../providers/✅-backported-spellbooks/EXACT-BINARY-SPELLS-0.1.2.md) ([run #38318268989](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38318268989)) confirmou seis IDs binários, SHA físico/publicador e bootstrap; preservou o metadata `0.1.0` distinto do filename `0.1.2`. **7/39 exatos / 32/39 pendentes**, +0 novas, mínimos **1851/1849**; gameplay e Survival ⚠️.

## Wind's Spellbooks 1.0.5 — sexta prova binária, 2026-10-12

A [auditoria exata](../providers/✅-winds-spellbooks/EXACT-BINARY-SPELLS-1.0.5.md) ([run #38312284152](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38312284152)) comprovou as sete identidades `wind_spellbooks:*`, hash físico/publicador igual e bootstrap. **6/39 exatos / 33/39 pendentes**, +0 novas; mínimos **1851/1849**. Sem aprovação de runtime, config ou Survival.

## Pendências de validação e cobertura global

O quadro operacional dos cinco itens solicitados encontra-se em [PENDENCIAS-MAGICAS-ATUAIS.md](PENDENCIAS-MAGICAS-ATUAIS.md). A [auditoria cross-domain (seis ciclos documentais)](AUDITORIA-CROSS-DOMAIN-2026-10-08.md) fixou 489/489 JARs fora da categoria física Magic (o loader NeoForge é uma entrada do índice, mas não é JAR de mod), com 142 candidatos prioritários (46 por nome + 96 por categoria). Agora são 107 dossiês individuais revisados documentalmente (11 lexicais + 96/96 por categoria), com as outras 35 entradas lexicais relacionadas a catálogos já existentes. A leitura documental prioritária não constitui extração/ausência binária de feitiços. As [onze passadas `OTHER`](AUDITORIA-OTHER-2026-10-09.md) revisaram documentalmente **346/347** dossiês (**1 ⛔ #272 sem dossiê**), elevando a **453 dossiês individuais** no universo cross-domain; os 347 continuam sujeitos à varredura binária. Esses números pertencem ao snapshot físico de 587 posições, não a um novo dump que incorpore as alterações posteriores descritas pelo sibling. A [varredura read-only de JARs](../../../docs/qa/nonmagic_physical_jar_triage.md) está implementada, ainda não executada na instância. Os 347 JARs do grupo `OTHER` permanecem no universo de auditoria binária, dos quais apenas #272 permanece sem dossiê documental certificado (⛔); 39 providers source/release-bounded seguem sob validação; **18/39** têm registro mágico binário fechado (Ypsilon's Fundamentalism 15 IDs, Fire's Ender Expansion 11 IDs, IronSable 7 IDs, Ars Elemental 47 IDs, Ars Zero 18 IDs, Ars Technica 11 IDs, Ars Controle 9 IDs, Ars Additions 5 IDs, Ars Hex 1 ID sob Malum, Crystal Chronicles 1 ID, Dreamless Spells 4 IDs, Paladin Spells 5 IDs, Wind's Spellbooks 7 IDs, Backported Spellbooks 6 IDs, Deeper & Darker Spellbooks 4 IDs, GTBC's Geomancy Plus 12 IDs, Farmer's Spell 'n Spellbooks 6 IDs e Ars 'n' Spells 5 IDs condicionados a Iron's), **21/39** continuam sem promoção exata. Consulte os checkpoints antes de afirmar cobertura total de feitiços.

### Paladin Spells 1.1.1 — cinco spells exatas no registro binário estático, 2026-10-12

A [prova física](../providers/✅-paladin-spells/EXACT-BINARY-SPELLS-1.1.1.md) ([run #38308575364](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38308575364)) demonstrou `paladin_spells:taunt`, `bulwark`, `sworn_protector`, `bedrock_skin` e `ram`. **5/39** exatos, **34/39** pendentes, +0 novos; mínimos **1851/1849** inalterados. Execução, eficácia, config e Survival ⚠️.

### Dreamless Spells 1.1.9 — 4/4 IDs binários estáticos, 2026-10-12

O [JAR oficial SHA-1-match e a inspeção Java 21](../providers/✅-dreamless-spells/EXACT-BINARY-SPELLS-1.1.9.md) ([run #38302406303](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38302406303)) verificaram `jadeskin`, `drained`, `dullard` e `doorway_effect`. **4/39** providers com registro exato, **35/39** pendentes, +0 novos, mínimos **1851/1849** preservados. Configuração, gate `Emptied`, mixin Counterspell e Survival ⚠️.

### Crystal Chronicles 0.1.3-alpha — 1/1 spell registry físico, 2026-10-12

[CI #38298343874](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38298343874) e [dossiê binário](../providers/✅-crystal-chronicles/EXACT-BINARY-SPELL-0.1.3-alpha.md) confirmam `crystal_chronicles:prismatic_portal`, 1/1 registro estático. Campanha: **3/39** exatos / **36/39** pendentes; **+0** novas identidades; mínimos **1851/1849** inalterados. Alpha, configuração, portal e Survival não testados.

### Ars Hex 5.0.4b — 1/1 registry mágico do JAR físico, 2026-10-12

A [auditoria física exata](../providers/✅-ars-hex/EXACT-BINARY-GLYPH-5.0.4b.md) [#38291974275](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38291974275) verificou `ars_hex:glyph_soul_shatter` e `ModList.isLoaded("malum")`, com Malum instalado no snapshot físico, e excluiu 3 perks do número de feitiços. **Segundo provider promovido no registro mágico: 2/39 `COUNTED_EXACT`, 37/39 pendentes**, sem novos objetos (**+0**), mínimos **1851 global / 1849 escopo**. Não houve teste da instância, config, efeitos nem Survival.

### Ars Additions 21.3.0 — cinco IDs binários concluídos com host exato, 2026-10-12

A [prova de ambos os JARs físicos](../providers/✅-ars-additions/HOST-GLYPH-IDS-EXACT-5.13.1.md), com [CI de auditoria #38266741543](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38266741543) aprovada, encerra os cinco IDs mágicos: `ars_additions:glyph_retaliate`, `ars_additions:glyph_mark`, `ars_additions:glyph_recall`, `ars_additions:ritual_chunk_loading`, `ars_additions:ritual_locate_structure`. O método `GlyphLib.prependGlyph` do Ars Nouveau físico 5.13.1 foi inspecionado diretamente; sem desvio condicional em helper. Assim Ars Additions passa **5/5 raízes para `COUNTED_EXACT`** e o quadro original dos 39 fica **1/39 promovido, 38/39 não promovidos**. Todas as cinco já estavam contadas: **+0**, mínimos **1851/1849** preservados; config, aquisição e Survival ainda ⚠️.

### Checkpoint histórico anterior — primeira prova estrutural binária entre 39, 2026-10-12

O [JAR físico hash-matched do publisher](../providers/✅-ars-additions/BINARY-REGISTRATION-21.3.0.md) foi inspecionado em [#38261401056](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38261401056) e [#38261976223](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38261976223): **3 glyphs + 2 rituais**, um perk excluído, bootstrap e 0 branches nos helpers. IDs dos glyphs ainda dependem do método `GlyphLib.prependGlyph` do Ars host, não executado. **1/39 evidências estruturais, 0/39 promoções `COUNTED_EXACT`**; 5 identidades `COUNTED_SOURCE_PINNED` preservadas, **+0**; mínimos globais **1851/1849**.

### Reconciliação de fichas já existentes no sibling — 2026-10-10

A [auditoria do delta de 20 dossiês modificados](AUDITORIA-DELTA-DOSSIER-SIBLING-2026-10-10.md) compara a modlist sibling em `de80b186…` e `f85c9acf…`. **Seis** fichas magic/adjacentes, incluindo Ars Delight, Ars Sable, Ace's Spell Utils, Apothic Enchanting, Hexalia e Mobstein, já tinham pastas ✅ no catálogo Black Arcana; as outras **14** fichas são revisões de documentação transversal. **Nenhum JAR novo, versão instalada nova ou registro de spell novo foi certificado por esse diff de Markdown.** Preservados os totais físicos, semânticos e gates binários.

### Delta pós-snapshot físico de 02–03/10/2026

A [auditoria adicional de quatro dossiês](AUDITORIA-DELTA-POS-SNAPSHOT-2026-10-10.md) separa **Cold Sweat: Altitude** e **Create: Bionics** (adições declaradas pelo usuário) da **substituição solicitada** Alcubierre → AeroWarptics. A última modlist **fisicamente certificada segue em 587 posições**; os dois acréscimos trazem **589 entradas conhecidas declaradas**, ainda sem nova inspeção de JAR ou ordem física. A troca de dois mods tem efeito líquido zero **somente se executada**. Alcubierre continua na posição histórica física **#018**; nenhum desses deltas pode receber posição 588/589 fictícia ou aumentar os **453 dossiês cross-domain** revisados no snapshot. Mecânicas térmicas, robôs e warp/rift de airship foram analisados por owner, **sem certificar spell ID novo**. ⚠️ AeroWarptics continua candidato temático a revisão de portal, não novo provider mágico comprovado. Preservados **1851/1849** mínimos semânticos, 39 registry binary-exact e 14 rotas Survival pendentes.

### Continuidade das fichas individuais — 2026-10-11

O catálogo de GTBC's Geomancy Plus 1.1.0-1.21.1 ganhou **12 fichas individualizadas** reconciliadas com a lista de roots e classes já presente no README e no audit exato do artefato do publicador. A contribuição **+12** desse provider já integrava o ledger; esta mudança representa **+0 novas identidades**, preservando **1851 global / 1849 no escopo** e a classificação `COUNTED_RELEASE_BOUNDED` (não houve inspeção nova de JAR físico, config implantada ou execução real).

A modlist sibling foi consultada em `neoforge-rpg-skilltree/main@84eba01ab4f08ae55ea66e7aa234dba0a8318e5b`: o índice mantém **587 posições físicas certificadas** congeladas, com adições/substituição pós-snapshot separadas em notas não certificadas. A comparação documental de `de80b186357cad20ba5b81892a8682777e96e35a` ao HEAD atual não autoriza alterar o inventário físico apenas por edição de Markdown. As 39 provas de registry binary-exact e 14 rotas de Survival do quadro de pendências permanecem abertas.

### BetterEnd 21.0.34 — fichas individuais, 2026-10-11

As **48/48** recipes `betterend:infusion` do artefato publisher=physical foram individualizadas em [fichas próprias](../providers/✅-betterend/INFUSION-RITUAL-CARDS-21.0.34.md), preservando recipe ID e resultado item por ficha; **39** livros encantados e **9** transformações. A ação separada do Eternal Portal permanece contabilizada uma vez. **+0 novas identidades** (mínimos **1851 / 1849** inalterados). Não foi realizado novo teste físico de JAR, de ingredientes/tempos, configurações ou Survival; o runtime e a Stage 06.05 permanecem condicionados.

### More Relics 1.7.7 — fichas individuais, 2026-10-11

Foram individualizadas **61/61** habilidades owner-scoped de **29** relíquias More Relics, deduplicadas por par `owner + ability root` conforme [inventário exato](../providers/✅-more-relics/ABILITY-INVENTORY-EXACT.md) e [fichas](../providers/✅-more-relics/ABILITY-CARDS-1.7.7-REL0128.md). A build instalada específica para **Relics 0.12.8** é hash-matched ao artefato oficial. **+0 novas identidades**, preservando mínimos **1851 global / 1849 no escopo**. Sem novo runtime/API ou QA de Survival; Stage 06.05 permanece 🟡.

### Reliquified Artifacts 1.0.8 — fichas individuais, 2026-10-11

O inventário source-pinned da build 1.0.8 teve as **52/52** habilidades owner-scoped individualizadas em [fichas independentes](../providers/✅-reliquified-artifacts/ABILITY-CARDS-1.0.8.md). São 48 owners Artifacts (47 classes, `DrinkingHatItem` compartilhado) com classificação `COUNTED_SOURCE_PINNED`. **+0 identidades**: mínimos globais **1851 / 1849** preservados. A igualdade binária source↔JAR físico, compatibilidade com Artifacts 13.2.5 efetivamente instalado, configuração, API e Survival permanecem ⚠️; nenhum runtime BA foi modificado.

### Goety Iron 3.1 — 12 rituais nominais, 2026-10-11

A [reextração textual do JAR físico hash-matched](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38186445480) preservou os [14 resource paths, subtipos, outcomes e conditions top-level](../providers/✅-goety-iron/RITUAL-INVENTORY-EXACT-3.1.md). **✅ 12/12 fichas não-Focus** em [RITUAL-CARDS-3.1.md](../providers/✅-goety-iron/RITUAL-CARDS-3.1.md): 10 conversões e 2 craft de item. Duas outras recipes são aquisição de Focus, já contado. `goety:jei_dummy/none` é placeholder, não identidade. **+0 novas identidades** (mínimos **1851 / 1849** inalterados); APIs, custos, inputs e Survival ficam ⚠️/⛔; Stage 06.05 continua 🟡.

### Goety Cataclysm 1.21.1-1.8.2 — 24 rituais exatos, 2026-10-11

Após o [workflow #38190078609](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38190078609), o JAR instalado/publisher hash-matched comprova [48/48 receitas de ritual](../providers/✅-goety-cataclysm/RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md). Foram individualizadas [24/24 fichas não-Focus](../providers/✅-goety-cataclysm/RITUAL-CARDS-1.21.1-1.8.2.md): 10 conversões, 13 summons e um fabricator; 24 aquisições de Focus não geram identidades adicionais. **+0 identidades**, mínimos **1851 / 1849**. Os quatro Focuses sem path ritual têm agora [paths `minecraft:crafting_shaped` e outputs verificáveis no JAR exato](../providers/✅-goety-cataclysm/FOCUS-CRAFTING-EXACT-1.21.1-1.8.2.md), auditados no [workflow #38191990175](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38191990175). Portanto **28/28 rotas de aquisição de Focus** estão nominalmente comprovadas; ingredientes e Survival seguem condicionados. Runtime/Survival ⚠️ e Stage 06.05 🟡.

## Situação da catalogação

- **164/164 diretórios canônicos** de providers com prefixo `✅-` e `README.md` presente; **0 ❌, 0 🟡, 0 ⚠️ ou ⛔ no prefixo de catálogo**.
- **97/97 dossiês da categoria física `Magic`** reconciliados com diretórios canônicos, incluindo aliases documentados no [checkpoint de correspondência](PHYSICAL-MAGIC-RECONCILIATION-2026-10-05.md). A categoria `Magic` não inclui todos os providers sobrenaturais cross-domain.
- **162 diretórios** fazem parte do escopo explicitamente definido pelo usuário: foram excluídos aqui **Traveloptics / T.O Magic n' Extras** e **Deeper and Darker, mod-base**. O addon **Deeper & Darker Spellbooks** permanece dentro do escopo.
- **Atenção à presença física:** o índice de 164 diretórios é um inventário histórico/canônico de catálogos, não uma afirmação de 164 JARs instalados. **Ars Morph** e **Woodwalkers SpellBooks** constam em pastas históricas, mas estão **ausentes** no snapshot físico certificado; não integram a soma semântica atual.
- **Mínimo estrito semântico global 1851** e **mínimo do escopo do usuário 1849**. São mínimos fundamentados no [ledger](SEMANTIC-MAGIC-COVERAGE.md); o denominador semântico final permanece aberto. Não há declaração de 100% dos registries físicos do pack.
- ✅ significa **identidades catalogadas / materializadas no limite da evidência disponível**. Não equivale a magia habilitada, adquirível em Survival ou compatível com todos os outros mods em runtime.
- As condições de configuração e os candidatos condicionais estão no [ledger de fechamento condicional](CONDITIONAL-PROVIDER-CLOSURE.md), nos README de cada provider e no [coletor de evidências](../../../docs/qa/provider-catalog-deployed-evidence.md). Não converter condições não verificadas em PASS.

## Fichas e inventários de alta cardinalidade

| Provider | Catálogo já disponível | Situação da evidência |
|---|---|---|
| Ars Nouveau | [Inventário Ars](../providers/✅-ars-nouveau/README.md) | 109 componentes/rituais distintos no ledger; composições arbitrárias não duplicadas |
| Iron's Spells 'n Spellbooks | [Inventário Iron's](../providers/✅-irons-spells/README.md) | base e addons segregados por autoria |
| Apprentice's Codex | [83 feitiços/fichas](../providers/✅-apprentice-codex/README.md) | versão 0.9.7.1 source-pinned |
| Monsters & Spellbooks | [98/98 fichas individuais](../providers/✅-monsters-spellbooks/SPELL-CARDS-RELEASE-INTERVAL-0.0.16.3.md) · [inventário](../providers/✅-monsters-spellbooks/SPELL-CATALOG.md) | ✅ identidade estática de 98/98 IDs/classes no JAR SHA-exato ([Java21 #39668594072](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39668594072)); ⚠️ loaded registry e Survival não comprovados; +0 novas identidades |
| Somake Spells | [83 registros e 83 fichas](../providers/✅-somake-spells/MAGIC-CARDS-1.0.9.md) | exato 1.0.9; alcance/configuração separados |
| Not Enough Glyphs | [40 glifos](../providers/✅-not-enough-glyphs/README.md) | 39 candidatos source-enabled; config ativa ainda condicionada |
| Ars Zero 2.0.2 | [12/12 fichas de capacidades](../providers/✅-ars-zero/GLYPH-CARDS-2.0.2.md) · [matriz da release](../providers/✅-ars-zero/GLYPH-CATALOG.md) | ✅ fichas `COUNTED_RELEASE_BOUNDED` / ⚠️ registry, API, Survival físicos pendentes; 4 glifos de compatibilidade desativados excluídos; +0 identidades |
| Ars Elemental 0.7.10.1 | [39/39 glyphs](../providers/✅-ars-elemental/GLYPH-CARDS-0.7.10.1.md) · [8/8 rituais](../providers/✅-ars-elemental/RITUAL-CARDS-0.7.10.1.md) | ✅ 47/47 fichas `COUNTED_SOURCE_PINNED` / ⚠️ 27 IDs não-filtros, config e Survival pendentes; Nullify Defense recipe desativada por default; +0 novas identidades |
| Hexalia 1.3.7 | [23 Nature's Rituals](../providers/✅-hexalia/NATURES-RITUAL-CARDS-1.3.7.md) · [6 Celestial Infusions](../providers/✅-hexalia/CELESTIAL-INFUSION-CARDS-1.3.7.md) | ✅ 29/29 provider-owned actions `COUNTED_SOURCE_PINNED` individualizadas; ⚠️ byte parity, config/Survival e APIs não comprovadas; +0 novas identidades |
| BetterEnd: New Dawn 21.0.34 | [48/48 Infusion Rituals](../providers/✅-betterend/INFUSION-RITUAL-CARDS-21.0.34.md) · [Eternal Portal](../providers/✅-betterend/rituals/ETERNAL-PORTAL-RITUAL.md) | ✅ 48 recipes `betterend:infusion` `COUNTED_EXACT` individualizadas, 1 ritual de portal separado; ⚠️ ingredientes/tempo por receita e Survival pendentes; +0 identidades |
| Ars Hex 5.0.4b | [Soul Shatter — 1/1 glyph](../providers/✅-ars-hex/GLYPH-CARDS-5.0.4b.md) | ✅ `COUNTED_SOURCE_PINNED`, Malum-conditioned and source-pinned ID `ars_hex:glyph_soul_shatter` / ⚠️ binary-runtime QA still open; +0 new identities |
| Relics 0.12.8 | [41/41 fichas de powers](../providers/✅-relics/ABILITY-CARDS-0.12.8.md) · [inventário exato](../providers/✅-relics/EXACT-0.12.8-ABILITY-INVENTORY.md) | ✅ 39 abilities + 2 synergies owner-scoped `COUNTED_EXACT` / ⚠️ runtime, Curios/Survival e API pendentes; +0 novas identidades |
| More Relics 1.7.7 (compat Relics 0.12.8) | [61 fichas owner-scoped](../providers/✅-more-relics/ABILITY-CARDS-1.7.7-REL0128.md) · [inventário exato](../providers/✅-more-relics/ABILITY-INVENTORY-EXACT.md) | ✅ 61/61 habilidades `COUNTED_EXACT` individualizadas em 29 owners; ⚠️ efeitos/config/Survival não verificados; +0 novas identidades |
| Reliquified Artifacts 1.0.8 | [52/52 fichas owner-scoped](../providers/✅-reliquified-artifacts/ABILITY-CARDS-1.0.8.md) · [inventário versionado](../providers/✅-reliquified-artifacts/ABILITY-INVENTORY-1.0.8.md) | ✅ 52 habilidades `COUNTED_SOURCE_PINNED` em 48 owners, 47 classes; ⚠️ paridade binária, config/Survival e APIs pendentes; +0 identidades |
| Tunes n' Tomes | [16 fichas de spells](../providers/✅-tunes-n-tomes/SPELL-CARDS-1.1.0-HOTFIX.md) | 16 nomes da página da editora, ids/classes/custos internos não verificados |
| GTBC's Geomancy Plus | [12 fichas de spells](../providers/✅-gtbcs-geomancy-plus/SPELL-CARDS-1.1.0-1.21.1.md) | 10 Geo + 2 Holy, roots/classes já registrados no artifact audit 1.1.0-1.21.1; +0 novos nesta materialização, aquisição/host runtime condicionados |
| Simply Swords | [66 ações individualizadas](../providers/✅-simply-swords/ACTION-CARDS-1.70.2.md) | alcance e Awakening ainda condicionados |
| Simply More | [24 ações sobrenaturais](../providers/✅-simply-more/README.md) | alcance, configuração e Mimicry ainda condicionados |
| Bloodlines | [29 fichas de Actions](../providers/✅-bloodlines/ACTION-CARDS-3.0.9.md) | 28 COUNTED_SOURCE_PINNED + 1 EXCLUDED (Sorcerous Strike); runtime/Survival ⚠️ condicionado; +0 novas identidades |
| Goety 3.1.4 | [123 fichas de Focus](../providers/✅-goety/FOCUS-CARDS-3.1.4.md) · [238 fichas de rituais não-Focus](../providers/✅-goety/RITUAL-CARDS-3.1.4.md) · [inventário exato 361](../providers/✅-goety/EXACT-3.1.4-SEMANTIC-INVENTORY.md) | ✅ 361/361 identidades Goety individualizadas com evidência `COUNTED_EXACT` / ⚠️ execução física, custos e runtime continuam condicionados; +0 novas identidades |
| Goety Cataclysm 1.21.1-1.8.2 | [28 Focuses](../providers/✅-goety-cataclysm/FOCUS-CARDS-1.21.1-1.8.2.md) · [24 fichas de rituais](../providers/✅-goety-cataclysm/RITUAL-CARDS-1.21.1-1.8.2.md) · [48 recipes rituais](../providers/✅-goety-cataclysm/RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md) · [4 recipes shaped](../providers/✅-goety-cataclysm/FOCUS-CRAFTING-EXACT-1.21.1-1.8.2.md) | ✅ 52 `COUNTED_EXACT` (28 Focus + 24 rituais); ✅ 28/28 caminhos de aquisição de Focus exatos (24 ritual + 4 shaped); ⚠️ ingredientes, custos, API e Survival não verificados; +0 objetos |
| Goety Iron 3.1 | [2/2 fichas de Focus](../providers/✅-goety-iron/FOCUS-CARDS-3.1.md) · [12/12 fichas de rituais](../providers/✅-goety-iron/RITUAL-CARDS-3.1.md) · [14/14 paths/outcomes](../providers/✅-goety-iron/RITUAL-INVENTORY-EXACT-3.1.md) | ✅ 2 Focuses + 12 rituais não-Focus `COUNTED_EXACT` individualizados, 10 conversões + 2 craft; ⚠️ QA físico/Survival pendente; +0 novas identidades |

## Inventário completo de providers da árvore canônica

Cada README é a entrada principal do provider. Ali ficam os links para spell registries, fichas individuais, rituais, efeitos, sistemas, exclusões e fontes quando aplicáveis. Um provider com **+0 objetos mágicos próprios** pode constar aqui para registrar explicitamente que sua contribuição é de biblioteca, compatibilidade, progressão, equipamento, efeito passivo ou infraestrutura: isso **não** cria uma magia fictícia.

| Provider/diretório | Catálogo | Evidência / README | Relação com o escopo |
|---|---|---|---|
| `a-good-place` | ✅ | [README](../providers/✅-a-good-place/README.md) | Dentro do inventário global |
| `aces-spell-utils` | ✅ | [README](../providers/✅-aces-spell-utils/README.md) | Dentro do inventário global |
| `acolyte` | ✅ | [README](../providers/✅-acolyte/README.md) | Dentro do inventário global |
| `aeromancy-additions` | ✅ | [README](../providers/✅-aeromancy-additions/README.md) | Dentro do inventário global |
| `alexs-caves-continued` | ✅ | [README](../providers/✅-alexs-caves-continued/README.md) | Dentro do inventário global |
| `alexs-mobs-continued` | ✅ | [README](../providers/✅-alexs-mobs-continued/README.md) | Dentro do inventário global |
| `alshanex-familiars` | ✅ | [README](../providers/✅-alshanex-familiars/README.md) | Dentro do inventário global |
| `apokinetics` | ✅ | [README](../providers/✅-apokinetics/README.md) | Dentro do inventário global |
| `apotheosis` | ✅ | [README](../providers/✅-apotheosis/README.md) | Dentro do inventário global |
| `apotheotic-creation` | ✅ | [README](../providers/✅-apotheotic-creation/README.md) | Dentro do inventário global |
| `apothic-attributes` | ✅ | [README](../providers/✅-apothic-attributes/README.md) | Dentro do inventário global |
| `apothic-compat` | ✅ | [README](../providers/✅-apothic-compat/README.md) | Dentro do inventário global |
| `apothic-compats` | ✅ | [README](../providers/✅-apothic-compats/README.md) | Dentro do inventário global |
| `apothic-enchanting` | ✅ | [README](../providers/✅-apothic-enchanting/README.md) | Dentro do inventário global |
| `apothic-spawners` | ✅ | [README](../providers/✅-apothic-spawners/README.md) | Dentro do inventário global |
| `apprentice-codex` | ✅ | [README](../providers/✅-apprentice-codex/README.md) | Dentro do inventário global |
| `ars-additions` | ✅ | [README](../providers/✅-ars-additions/README.md) | Dentro do inventário global |
| `ars-controle` | ✅ | [README](../providers/✅-ars-controle/README.md) | Dentro do inventário global |
| `ars-creo` | ✅ | [README](../providers/✅-ars-creo/README.md) | Dentro do inventário global |
| `ars-elemancy` | ✅ | [README](../providers/✅-ars-elemancy/README.md) | Dentro do inventário global |
| `ars-elemental` | ✅ | [README](../providers/✅-ars-elemental/README.md) | Dentro do inventário global |
| `ars-hex` | ✅ | [README](../providers/✅-ars-hex/README.md) | Dentro do inventário global |
| `ars-morph` | ✅ | [README](../providers/✅-ars-morph/README.md) | Dentro do inventário global |
| `ars-n-spells` | ✅ | [README](../providers/✅-ars-n-spells/README.md) | Dentro do inventário global |
| `ars-nouveau` | ✅ | [README](../providers/✅-ars-nouveau/README.md) | Dentro do inventário global |
| `ars-polymorphia` | ✅ | [README](../providers/✅-ars-polymorphia/README.md) | Dentro do inventário global |
| `ars-sable` | ✅ | [README](../providers/✅-ars-sable/README.md) | Dentro do inventário global |
| `ars-sophisticated-compat` | ✅ | [README](../providers/✅-ars-sophisticated-compat/README.md) | Dentro do inventário global |
| `ars-technica` | ✅ | [README](../providers/✅-ars-technica/README.md) | Dentro do inventário global |
| `ars-two-way-portals` | ✅ | [README](../providers/✅-ars-two-way-portals/README.md) | Dentro do inventário global |
| `ars-zero` | ✅ | [README](../providers/✅-ars-zero/README.md) | Dentro do inventário global |
| `arsdelight` | ✅ | [README](../providers/✅-arsdelight/README.md) | Dentro do inventário global |
| `artifacts` | ✅ | [README](../providers/✅-artifacts/README.md) | Dentro do inventário global |
| `asterism-arcanum` | ✅ | [README](../providers/✅-asterism-arcanum/README.md) | Dentro do inventário global |
| `backported-spellbooks` | ✅ | [README](../providers/✅-backported-spellbooks/README.md) | Dentro do inventário global |
| `betterend` | ✅ | [README](../providers/✅-betterend/README.md) | Dentro do inventário global |
| `betternether` | ✅ | [README](../providers/✅-betternether/README.md) | Dentro do inventário global |
| `bloodlines` | ✅ | [README](../providers/✅-bloodlines/README.md) | Dentro do inventário global |
| `born-in-chaos` | ✅ | [README](../providers/✅-born-in-chaos/README.md) | Dentro do inventário global |
| `bosses-of-mass-destruction` | ✅ | [README](../providers/✅-bosses-of-mass-destruction/README.md) | Dentro do inventário global |
| `bosses-rise` | ✅ | [README](../providers/✅-bosses-rise/README.md) | Dentro do inventário global |
| `cataclysm` | ✅ | [README](../providers/✅-cataclysm/README.md) | Dentro do inventário global |
| `cataclysm-spellbooks` | ✅ | [README](../providers/✅-cataclysm-spellbooks/README.md) | Dentro do inventário global |
| `cold-sweat` | ✅ | [README](../providers/✅-cold-sweat/README.md) | Dentro do inventário global |
| `companions` | ✅ | [README](../providers/✅-companions/README.md) | Dentro do inventário global |
| `corail-tombstone` | ✅ | [README](../providers/✅-corail-tombstone/README.md) | Dentro do inventário global |
| `create-chromatic-return` | ✅ | [README](../providers/✅-create-chromatic-return/README.md) | Dentro do inventário global |
| `create-cold-sweat` | ✅ | [README](../providers/✅-create-cold-sweat/README.md) | Dentro do inventário global |
| `create-deep-dark` | ✅ | [README](../providers/✅-create-deep-dark/README.md) | Dentro do inventário global |
| `create-dragons-plus` | ✅ | [README](../providers/✅-create-dragons-plus/README.md) | Dentro do inventário global |
| `create-dreams-n-desires` | ✅ | [README](../providers/✅-create-dreams-n-desires/README.md) | Dentro do inventário global |
| `create-enchantable-machinery` | ✅ | [README](../providers/✅-create-enchantable-machinery/README.md) | Dentro do inventário global |
| `create-enchantment-industry` | ✅ | [README](../providers/✅-create-enchantment-industry/README.md) | Dentro do inventário global |
| `create-enchantment-industry-plus` | ✅ | [README](../providers/✅-create-enchantment-industry-plus/README.md) | Dentro do inventário global |
| `create-ender-transmission` | ✅ | [README](../providers/✅-create-ender-transmission/README.md) | Dentro do inventário global |
| `create-fantasizing-again` | ✅ | [README](../providers/✅-create-fantasizing-again/README.md) | Dentro do inventário global |
| `create-mechanical-companion` | ✅ | [README](../providers/✅-create-mechanical-companion/README.md) | Dentro do inventário global |
| `create-mechanical-spawner` | ✅ | [README](../providers/✅-create-mechanical-spawner/README.md) | Dentro do inventário global |
| `create-mobile-packages` | ✅ | [README](../providers/✅-create-mobile-packages/README.md) | Dentro do inventário global |
| `create-more-automation` | ✅ | [README](../providers/✅-create-more-automation/README.md) | Dentro do inventário global |
| `create-more-features` | ✅ | [README](../providers/✅-create-more-features/README.md) | Dentro do inventário global |
| `create-teleporters-remastered` | ✅ | [README](../providers/✅-create-teleporters-remastered/README.md) | Dentro do inventário global |
| `create-wizardry` | ✅ | [README](../providers/✅-create-wizardry/README.md) | Dentro do inventário global |
| `creating-space` | ✅ | [README](../providers/✅-creating-space/README.md) | Dentro do inventário global |
| `crystal-chronicles` | ✅ | [README](../providers/✅-crystal-chronicles/README.md) | Dentro do inventário global |
| `deeper-and-darker` | ✅ | [README](../providers/✅-deeper-and-darker/README.md) | Fora do escopo específico |
| `deeper-and-darker-spellbooks` | ✅ | [README](../providers/✅-deeper-and-darker-spellbooks/README.md) | Dentro do inventário global |
| `dimensional-sable` | ✅ | [README](../providers/✅-dimensional-sable/README.md) | Dentro do inventário global |
| `dis-enchanting-table` | ✅ | [README](../providers/✅-dis-enchanting-table/README.md) | Dentro do inventário global |
| `discerning-the-eldritch` | ✅ | [README](../providers/✅-discerning-the-eldritch/README.md) | Dentro do inventário global |
| `dragon-care` | ✅ | [README](../providers/✅-dragon-care/README.md) | Dentro do inventário global |
| `dreamless-spells` | ✅ | [README](../providers/✅-dreamless-spells/README.md) | Dentro do inventário global |
| `dungeons-delight` | ✅ | [README](../providers/✅-dungeons-delight/README.md) | Dentro do inventário global |
| `dynamic-rpg-resource-bars` | ✅ | [README](../providers/✅-dynamic-rpg-resource-bars/README.md) | Dentro do inventário global |
| `efiscompat` | ✅ | [README](../providers/✅-efiscompat/README.md) | Dentro do inventário global |
| `eidolon-repraised` | ✅ | [README](../providers/✅-eidolon-repraised/README.md) | Dentro do inventário global |
| `emf-compat-iron-spells` | ✅ | [README](../providers/✅-emf-compat-iron-spells/README.md) | Dentro do inventário global |
| `enchantment-descriptions` | ✅ | [README](../providers/✅-enchantment-descriptions/README.md) | Dentro do inventário global |
| `enders-spells-and-stuff-requiem` | ✅ | [README](../providers/✅-enders-spells-and-stuff-requiem/README.md) | Dentro do inventário global |
| `epic-fight` | ✅ | [README](../providers/✅-epic-fight/README.md) | Dentro do inventário global |
| `familiarslib` | ✅ | [README](../providers/✅-familiarslib/README.md) | Dentro do inventário global |
| `fantasy-armor` | ✅ | [README](../providers/✅-fantasy-armor/README.md) | Dentro do inventário global |
| `farmers-spell` | ✅ | [README](../providers/✅-farmers-spell/README.md) | Dentro do inventário global |
| `fires-ender-expansion` | ✅ | [README](../providers/✅-fires-ender-expansion/README.md) | Dentro do inventário global |
| `gaze` | ✅ | [README](../providers/✅-gaze/README.md) | Dentro do inventário global |
| `goety` | ✅ | [README](../providers/✅-goety/README.md) | Dentro do inventário global |
| `goety-cataclysm` | ✅ | [README](../providers/✅-goety-cataclysm/README.md) | Dentro do inventário global |
| `goety-iron` | ✅ | [README](../providers/✅-goety-iron/README.md) | Dentro do inventário global |
| `grapplemod-skybound` | ✅ | [README](../providers/✅-grapplemod-skybound/README.md) | Dentro do inventário global |
| `gtbcs-geomancy-plus` | ✅ | [README](../providers/✅-gtbcs-geomancy-plus/README.md) | Dentro do inventário global |
| `gtbcs-spelllib` | ✅ | [README](../providers/✅-gtbcs-spelllib/README.md) | Dentro do inventário global |
| `hazen-n-stuff` | ✅ | [README](../providers/✅-hazen-n-stuff/README.md) | Dentro do inventário global |
| `hazentouvelib` | ✅ | [README](../providers/✅-hazentouvelib/README.md) | Dentro do inventário global |
| `hexalia` | ✅ | [README](../providers/✅-hexalia/README.md) | Dentro do inventário global |
| `ice-and-fire-ce` | ✅ | [README](../providers/✅-ice-and-fire-ce/README.md) | Dentro do inventário global |
| `ice-and-fire-dread-land` | ✅ | [README](../providers/✅-ice-and-fire-dread-land/README.md) | Dentro do inventário global |
| `ignis-soulfires` | ✅ | [README](../providers/✅-ignis-soulfires/README.md) | Dentro do inventário global |
| `ignis-soulfires-spellbooks` | ✅ | [README](../providers/✅-ignis-soulfires-spellbooks/README.md) | Dentro do inventário global |
| `immersive-portal-irons-spells-addon` | ✅ | [README](../providers/✅-immersive-portal-irons-spells-addon/README.md) | Dentro do inventário global |
| `immersive-portals-true-immersion` | ✅ | [README](../providers/✅-immersive-portals-true-immersion/README.md) | Dentro do inventário global |
| `integrated-villages` | ✅ | [README](../providers/✅-integrated-villages/README.md) | Dentro do inventário global |
| `irons-apothic` | ✅ | [README](../providers/✅-irons-apothic/README.md) | Dentro do inventário global |
| `irons-gems-n-jewelry` | ✅ | [README](../providers/✅-irons-gems-n-jewelry/README.md) | Dentro do inventário global |
| `irons-lib` | ✅ | [README](../providers/✅-irons-lib/README.md) | Dentro do inventário global |
| `irons-spellbooks-kubejs` | ✅ | [README](../providers/✅-irons-spellbooks-kubejs/README.md) | Dentro do inventário global |
| `irons-spells` | ✅ | [README](../providers/✅-irons-spells/README.md) | Dentro do inventário global |
| `irons-spells-recolor` | ✅ | [README](../providers/✅-irons-spells-recolor/README.md) | Dentro do inventário global |
| `ironsable` | ✅ | [README](../providers/✅-ironsable/README.md) | Dentro do inventário global |
| `ironsable-x-winds-spellbooks` | ✅ | [README](../providers/✅-ironsable-x-winds-spellbooks/README.md) | Dentro do inventário global |
| `iss-magic-from-the-east` | ✅ | [README](../providers/✅-iss-magic-from-the-east/README.md) | Dentro do inventário global |
| `kubejs-ars-nouveau` | ✅ | [README](../providers/✅-kubejs-ars-nouveau/README.md) | Dentro do inventário global |
| `legendary-monsters` | ✅ | [README](../providers/✅-legendary-monsters/README.md) | Dentro do inventário global |
| `legendary-spellbooks` | ✅ | [README](../providers/✅-legendary-spellbooks/README.md) | Dentro do inventário global |
| `leyline-spellbooks` | ✅ | [README](../providers/✅-leyline-spellbooks/README.md) | Dentro do inventário global |
| `malum` | ✅ | [README](../providers/✅-malum/README.md) | Dentro do inventário global |
| `mobstein` | ✅ | [README](../providers/✅-mobstein/README.md) | Dentro do inventário global |
| `monsters-spellbooks` | ✅ | [README](../providers/✅-monsters-spellbooks/README.md) | Dentro do inventário global |
| `more-relics` | ✅ | [README](../providers/✅-more-relics/README.md) | Dentro do inventário global |
| `mowzies-cataclysm` | ✅ | [README](../providers/✅-mowzies-cataclysm/README.md) | Dentro do inventário global |
| `mowzies-mobs` | ✅ | [README](../providers/✅-mowzies-mobs/README.md) | Dentro do inventário global |
| `northstar-redux` | ✅ | [README](../providers/✅-northstar-redux/README.md) | Dentro do inventário global |
| `not-enough-glyphs` | ✅ | [README](../providers/✅-not-enough-glyphs/README.md) | Dentro do inventário global |
| `ozymandias-sundries` | ✅ | [README](../providers/✅-ozymandias-sundries/README.md) | Dentro do inventário global |
| `paladin-spells` | ✅ | [README](../providers/✅-paladin-spells/README.md) | Dentro do inventário global |
| `photon` | ✅ | [README](../providers/✅-photon/README.md) | Dentro do inventário global |
| `pickable-orbs` | ✅ | [README](../providers/✅-pickable-orbs/README.md) | Dentro do inventário global |
| `portable-hole` | ✅ | [README](../providers/✅-portable-hole/README.md) | Dentro do inventário global |
| `protection-pixel` | ✅ | [README](../providers/✅-protection-pixel/README.md) | Dentro do inventário global |
| `pufferfishs-attributes` | ✅ | [README](../providers/✅-pufferfishs-attributes/README.md) | Dentro do inventário global |
| `pufferfishs-skills` | ✅ | [README](../providers/✅-pufferfishs-skills/README.md) | Dentro do inventário global |
| `pufferfishs-unofficial-additions` | ✅ | [README](../providers/✅-pufferfishs-unofficial-additions/README.md) | Dentro do inventário global |
| `relics` | ✅ | [README](../providers/✅-relics/README.md) | Dentro do inventário global |
| `reliquified-ars-nouveau` | ✅ | [README](../providers/✅-reliquified-ars-nouveau/README.md) | Dentro do inventário global |
| `reliquified-artifacts` | ✅ | [README](../providers/✅-reliquified-artifacts/README.md) | Dentro do inventário global |
| `reliquified-irons-spells-n-spellbooks` | ✅ | [README](../providers/✅-reliquified-irons-spells-n-spellbooks/README.md) | Dentro do inventário global |
| `reliquified-l-enders-cataclysm` | ✅ | [README](../providers/✅-reliquified-l-enders-cataclysm/README.md) | Dentro do inventário global |
| `reliquified-lenders-cataclysm-new-relics-fix` | ✅ | [README](../providers/✅-reliquified-lenders-cataclysm-new-relics-fix/README.md) | Dentro do inventário global |
| `runiclib` | ✅ | [README](../providers/✅-runiclib/README.md) | Dentro do inventário global |
| `shadowsz` | ✅ | [README](../providers/✅-shadowsz/README.md) | Dentro do inventário global |
| `simply-more` | ✅ | [README](../providers/✅-simply-more/README.md) | Dentro do inventário global |
| `simply-swords` | ✅ | [README](../providers/✅-simply-swords/README.md) | Dentro do inventário global |
| `simply-swords-cataclysm` | ✅ | [README](../providers/✅-simply-swords-cataclysm/README.md) | Dentro do inventário global |
| `sky-aesthetics` | ✅ | [README](../providers/✅-sky-aesthetics/README.md) | Dentro do inventário global |
| `snow-real-magic` | ✅ | [README](../providers/✅-snow-real-magic/README.md) | Dentro do inventário global |
| `somake-spells` | ✅ | [README](../providers/✅-somake-spells/README.md) | Dentro do inventário global |
| `soul-fire-d` | ✅ | [README](../providers/✅-soul-fire-d/README.md) | Dentro do inventário global |
| `spell-actionbar` | ✅ | [README](../providers/✅-spell-actionbar/README.md) | Dentro do inventário global |
| `spell-codex-specs` | ✅ | [README](../providers/✅-spell-codex-specs/README.md) | Dentro do inventário global |
| `starbunclemania` | ✅ | [README](../providers/✅-starbunclemania/README.md) | Dentro do inventário global |
| `toxony` | ✅ | [README](../providers/✅-toxony/README.md) | Dentro do inventário global |
| `traveloptics` | ✅ | [README](../providers/✅-traveloptics/README.md) | Fora do escopo específico |
| `tunes-n-tomes` | ✅ | [README](../providers/✅-tunes-n-tomes/README.md) | Dentro do inventário global |
| `vampire-spells-addon` | ✅ | [README](../providers/✅-vampire-spells-addon/README.md) | Dentro do inventário global |
| `vampiric-ageing` | ✅ | [README](../providers/✅-vampiric-ageing/README.md) | Dentro do inventário global |
| `vampirism` | ✅ | [README](../providers/✅-vampirism/README.md) | Dentro do inventário global |
| `vampirism-integrations` | ✅ | [README](../providers/✅-vampirism-integrations/README.md) | Dentro do inventário global |
| `waystones` | ✅ | [README](../providers/✅-waystones/README.md) | Dentro do inventário global |
| `weapons-of-miracles` | ✅ | [README](../providers/✅-weapons-of-miracles/README.md) | Dentro do inventário global |
| `werewolves` | ✅ | [README](../providers/✅-werewolves/README.md) | Dentro do inventário global |
| `winds-spellbooks` | ✅ | [README](../providers/✅-winds-spellbooks/README.md) | Dentro do inventário global |
| `woodwalkers-spellbooks` | ✅ | [README](../providers/✅-woodwalkers-spellbooks/README.md) | Dentro do inventário global |
| `ypsilons-fundamentalism` | ✅ | [README](../providers/✅-ypsilons-fundamentalism/README.md) | Dentro do inventário global |
| `yungs-better-end-island` | ✅ | [README](../providers/✅-yungs-better-end-island/README.md) | Dentro do inventário global |
| `yungs-better-witch-huts` | ✅ | [README](../providers/✅-yungs-better-witch-huts/README.md) | Dentro do inventário global |

## Interpretação obrigatória e continuidade

- Não há diretórios canônicos da árvore atual faltando README. Os **97/97** da categoria física `Magic` e o inventário cross-domain atual estão catalogados estruturalmente.
- O **universo físico completo dos 587 mods** contém categorias não-mágicas. A declaração de que *não exista mais nenhum* poder semântico oculto em um desses JARs exigiria uma nova auditoria física integral, não uma inferência a partir de nomes/prefixos.
- Os **281 objetos/famílias de ações condicionais** registrados na auditoria são identidades já catalogadas, não 281 feitiços sem ficha a serem inventados. Sua confirmação em Survival/runtime exige configuração e evidência da instância.
- A discrepância entre NeoForge físico **21.1.250** e baseline Gradle **21.1.248** permanece identificada, sem alterar o build automaticamente.
- Black Arcana detém autoridade sobre seu casting, rituais, domains, Arcane Danger, Corruption, Strain, persistência e world safety. O RPG Skill Tree continua sibling de atributos, perks, Mastery e gates via contrato verificado.
