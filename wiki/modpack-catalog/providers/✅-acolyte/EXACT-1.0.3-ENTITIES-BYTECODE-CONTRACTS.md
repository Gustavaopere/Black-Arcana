# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`entities/`)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| ZIP | 469 entradas (359 arquivos, 110 diretórios); 93 classfiles |
| TOML embarcado | `modId="acolyte"`, `version="1.0.3"`, NeoForge `[21.1.205,)`, Minecraft `[1.21,1.21.1]` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): igualdade publisher↔instalado é **evidência suplementar**. O gate canônico permanece `installed_artifact_identity=NOT_VERIFIED`; este dossiê não altera manifesto, validadores ou CI. Leitura somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21.0.12, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
py -3 scratch\acolyte-103-evidence\verify_entities.py
py -3 scratch\acolyte-103-evidence\collect_entity_resources.py
py -3 scratch\acolyte-103-evidence\make_entities_dossier.py
py -3 scratch\acolyte-103-evidence\verify_entity_resources.py
```

O dump `javap_entities.txt` tem SHA-256 `a34e87b93b2ad25e0de2e1b8edcf92d4a7000ae62d1d9f22ba0d06a9a4e0685d`. Dumps, scripts e relatórios ficam em `scratch/acolyte-103-evidence/` (fora do repositório). O catálogo não publica disassembly, assets nem implementação; registra apenas classe, método, descritor, PC, caminho e constante necessários ao contrato.

## 2. Recorte e universo deste dossiê

Este dossiê cobre **10 objetos independentes** da família `entities/`, em ordem alfabética: `demon-archer`, `demon-family`, `demon-mage`, `demon-warrior`, `horn-merchant`, `human-archer`, `human-family`, `human-mage`, `human-warrior`, `lieutenant`.

O inventário de registro contém **8 IDs independentes** confirmados em `ModEntityRegistry.<clinit>()`: `demon_archer`, `demon_mage`, `demon_warrior`, `horn_merchant`, `human_archer`, `human_mage`, `human_warrior`, `lieutenant`. `demon-family` e `human-family` são fichas de suporte para as bases abstratas/model/renderer compartilhadas; **não** fabricam IDs `acolyte:demon` ou `acolyte:human`. Nenhum destes objetos registra `AbstractSpell` próprio: **+0 magias semânticas Acolyte**; todos os efeitos de spell referenciados permanecem sob o Iron's.

Com os 27 objetos de `config/`, `economy/` e `encounters/` já integrados, o recorte certificado passa a **37 de 74 fichas observadas**; as **37 restantes** mantêm o estado anterior. Este lote **não** fecha o universo integral de Acolyte (`provider_universe_closed=false`).

Verificação cruzada: **59 checagens bytecode**, **0 falhas**; **51 recursos** citados, **0 ausentes**; **8/8 IDs de registro** presentes; **4 tabelas de loot de entidade** lidas por parser próprio. A igualdade de hash com o JAR físico é suplementar e não promove QA, hook ou universo integral.

## 3. Bytecode verificado

Cada linha foi resolvida no dump SHA-256 `a34e87b93b2ad25e0de2e1b8edcf92d4a7000ae62d1d9f22ba0d06a9a4e0685d` por classe, fragmento de método e instruções esperadas. `PC final` é o último offset do corpo selecionado; os offsets seguintes são os PCs onde os tokens materialmente relevantes foram encontrados.

| Verificação | Classe | Método / trecho | PC final | Fatos observados |
|---|---|---|---:|---|
| demon-archer: archetype | `DemonArcherEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String demon/archer`@0 |
| demon-archer: attributes | `DemonArcherEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 37 | `dconst_0`@6; `double 40.0d`@13; `double 32.0d`@22; `double 0.25d`@31; `@37`@True |
| demon-archer: barrage | `DemonArcherEntity` | `protected void registerArchetypeGoals();` | 160 | `SpellBarrageGoal`@36; `bipush 20`@27; `@59`@True |
| demon-archer: single use | `DemonArcherEntity` | `protected void registerArchetypeGoals();` | 160 | `SingleUseSpellGoal`@93; `@112`@True |
| demon-archer: ranged goal | `DemonArcherEntity` | `protected void registerArchetypeGoals();` | 160 | `UniversalRangedGoal`@128; `float 15.0f`@135; `@140`@True |
| demon-archer: arrow | `DemonArcherEntity` | `public void performRangedAttack(net.minecraft.world.entity....` | 217 | `getMobArrow`@15; `String attack_damage`@26; `double 6.0d`@28; `double 2.0d`@34; `ddiv`@37; `@38`@True |
| demon-archer: aim/inaccuracy | `DemonArcherEntity` | `public void performRangedAttack(net.minecraft.world.entity....` | 217 | `double 0.3333d`@53; `double 0.2d`@96; `double 0.6d`@105; `fconst_2`@125; `float 14.0f`@126; `float 4.0f`@139; `fmul`@141; `fsub`@142; `shoot:(DDDFF)V`@143 |
| demon-archer: anim timer | `DemonArcherEntity` | `public void performRangedAttack(net.minecraft.world.entity....` | 217 | `bipush 15`@212; `@212`@True |
| demon-mage: archetype | `DemonMageEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String demon/mage`@0 |
| demon-mage: attributes | `DemonMageEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 37 | `double 30.0d`@13; `double 24.0d`@22; `double 0.25d`@31; `@37`@True |
| demon-mage: wizard | `DemonMageEntity` | `protected void registerArchetypeGoals();` | 196 | `WizardAttackGoal`@78; `setSpellQuality`@108; `float 0.1f`@105; `@193`@True |
| demon-warrior: archetype | `DemonWarriorEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String demon/warrior`@0 |
| demon-warrior: attributes | `DemonWarriorEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 53 | `double 30.0d`@20; `double 24.0d`@29; `double 0.25d`@47; `double 3.5d`@38; `@53`@True |
| demon-warrior: melee interval | `DemonWarriorEntity` | `protected void registerArchetypeGoals();` | 205 | `WarriorMeleeGoal`@130; `idiv`@123; `bipush 10`@126; `float 0.3f`@143; `float 1.3f`@157; `@202`@True |
| demon-family: goals | `DemonEntity` | `protected void registerGoals();` | 91 | `@91`@True |
| demon-family: target priorities | `DemonEntity` | `private void registerTargetGoals();` | 117 | `@117`@True |
| demon-family: allegiance | `DemonEntity` | `public boolean isAlliedTo(net.minecraft.world.entity.Entity);` | 27 | `LieutenantEntity`@16; `@27`@True |
| demon-family: hurt filter | `DemonEntity` | `public boolean hurt(net.minecraft.world.damagesource.Damage...` | 27 | `@27`@True |
| demon-family: persistence | `DemonEntity` | `public void addAdditionalSaveData(net.minecraft.nbt.Compoun...` | 67 | `String SkinVariant`@6; `String BiomeFolder`@17; `String ArchetypeProfile`@54; `@67`@True |
| demon-family: cast callback | `DemonEntity` | `public void castComplete();` | 53 | `bipush 20`@44; `@53`@True |
| demon-family: fallback texture | `DemonEntity` | `<clinit>()V` | 45 | `String textures/entity/generic_skin/plains/human0.png`@3 |
| demon-family: spawn rules | `ModUtils` | `public static <T extends net.minecraft.world.entity.Mob> bo...` | 86 | `@86`@True |
| horn-merchant: attributes | `HornMerchantEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 30 | `double 20.0d`@6; `double 0.5d`@15; `double 48.0d`@24; `@30`@True |
| horn-merchant: trades | `HornMerchantEntity` | `protected void updateTrades();` | 421 | `@421`@True |
| horn-merchant: interact | `HornMerchantEntity` | `public net.minecraft.world.InteractionResult mobInteract(ne...` | 53 | `@53`@True |
| horn-merchant: trade XP | `HornMerchantEntity` | `public void notifyTrade(net.minecraft.world.item.trading.Me...` | 46 | `ExperienceOrb.award`@43; `@46`@True |
| horn-merchant: spawn delay | `HornMerchantSpawner` | `public int tick(net.minecraft.server.level.ServerLevel, boo...` | 74 | `sipush 24000`@17; `@74`@True |
| horn-merchant: spawn chance | `HornMerchantSpawner` | `public int tick(net.minecraft.server.level.ServerLevel, boo...` | 74 | `bipush 100`@55; `bipush 15`@62; `@74`@True |
| horn-merchant: spawn offsets | `HornMerchantSpawner` | `private int spawnMerchantNearPlayer(net.minecraft.server.le...` | 165 | `bipush 24`@16; `bipush 16`@19; `nextInt`@21; `@165`@True |
| horn-merchant: despawn | `HornMerchantEntity` | `public void addAdditionalSaveData(net.minecraft.nbt.Compoun...` | 16 | `String DespawnDelay`@6; `@16`@True |
| horn-merchant: gamerule | `ModGameRules` | `<clinit>()V` | 75 | `String allowHornMerchantSpawning`@30 |
| human-archer: archetype | `HumanArcherEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String human/archer`@0 |
| human-archer: attributes | `HumanArcherEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 37 | `double 40.0d`@13; `double 32.0d`@22; `double 0.25d`@31; `@37`@True |
| human-archer: arrow | `HumanArcherEntity` | `public void performRangedAttack(net.minecraft.world.entity....` | 208 | `getMobArrow`@15; `String attack_damage`@26; `double 6.0d`@28; `double 2.0d`@34; `ddiv`@37; `iconst_3`@126; `ArchetypeProfile.tier`@131; `isub`@134; `i2f`@135; `shoot:(DDDFF)V`@136 |
| human-archer: sounds | `HumanArcherEntity` | `protected net.minecraft.sounds.SoundEvent getAmbientSound();` | 3 | `EVOKER_AMBIENT`@0 |
| human-family: goals | `HumanEntity` | `protected void registerGoals();` | 328 | `double 1.399999976158142d`@81; `float 30.0f`@108; `@325`@True |
| human-family: allegiance | `HumanEntity` | `public boolean isAlliedTo(net.minecraft.world.entity.Entity);` | 119 | `AbstractVillager`@11; `@119`@True |
| human-family: hurt filter | `HumanEntity` | `public boolean hurt(net.minecraft.world.damagesource.Damage...` | 129 | `PriestEntity`@32; `@129`@True |
| human-family: spawn save | `HumanEntity` | `public void addAdditionalSaveData(net.minecraft.nbt.Compoun...` | 88 | `String OrderedToStay`@47; `String SkinVariant`@11; `String BiomeFolder`@22; `@88`@True |
| human-family: cast callback | `HumanEntity` | `public void initiateCastSpell(io.redspace.ironsspellbooks.a...` | 22 | `resolveAnimFile`@5; `@22`@True |
| human-family: anger timer | `HumanEntity` | `public void startPersistentAngerTimer();` | 22 | `sipush 200`@0; `@22`@True |
| human-family: spawn exclusion | `ModUtils` | `public static <T extends net.minecraft.world.entity.Mob> bo...` | 111 | `double 300.0d`@85; `inflate:(D)`@88; `@111`@True |
| human-mage: archetype | `HumanMageEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String human/mage`@0 |
| human-mage: attributes | `HumanMageEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 37 | `double 40.0d`@13; `double 24.0d`@22; `double 0.25d`@31; `@37`@True |
| human-mage: wizard | `HumanMageEntity` | `protected void registerArchetypeGoals();` | 196 | `WizardAttackGoal`@78; `setSpellQuality`@108; `@193`@True |
| human-warrior: archetype | `HumanWarriorEntity` | `protected java.lang.String getArchetypeName();` | 2 | `String human/warrior`@0 |
| human-warrior: attributes | `HumanWarriorEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 53 | `double 60.0d`@20; `double 24.0d`@29; `double 0.25d`@47; `double 3.5d`@38; `@53`@True |
| human-warrior: melee | `HumanWarriorEntity` | `protected void registerArchetypeGoals();` | 172 | `WarriorMeleeGoal`@130; `idiv`@123; `float 0.3f`@143; `float 1.3f`@157; `@172`@True |
| lieutenant: attributes | `LieutenantEntity` | `public static net.minecraft.world.entity.ai.attributes.Attr...` | 71 | `double 180.0d`@13; `double 25.0d`@22; `double 0.8d`@31; `double 2.0d`@40; `dconst_1`@49; `double 3.5d`@56; `double 0.19d`@65; `@71`@True |
| lieutenant: goals | `LieutenantEntity` | `protected void registerGoals();` | 134 | `@134`@True |
| lieutenant: projectile mitigation | `LieutenantEntity` | `public boolean hurt(net.minecraft.world.damagesource.Damage...` | 65 | `float 0.75f`@32; `@65`@True |
| lieutenant: attack data | `LieutenantEntity$AttackType` | `<clinit>()V` | 205 | `String sword_double_slash`@9; `String sword_lunge`@139; `bipush 43`@7; `bipush 76`@137; `@205`@True |
| lieutenant: blood step | `LieutenantAnimatedWarlockAttackGoal` | `protected void handleAttackLogic(double);` | 790 | `sipush 180`@135; `BLOOD_STEP`@117; `@736`@True |
| lieutenant: stomp | `LieutenantAnimatedWarlockAttackGoal` | `protected void handleAttackLogic(double);` | 790 | `bipush 120`@726; `STOMP`@708 |
| lieutenant: lunge | `LieutenantAnimatedWarlockAttackGoal` | `protected void handleAttackLogic(double);` | 790 | `double 2.4d`@415; `double 0.5d`@418; `double 0.15d`@428; `float 0.45f`@499 |
| lieutenant: summon cap | `LieutenantEntity` | `protected void customServerAiStep();` | 86 | `sipush 240`@15; `long 2l`@66; `@86`@True |
| lieutenant: summon uuid save | `LieutenantEntity` | `public void addAdditionalSaveData(net.minecraft.nbt.Compoun...` | 65 | `String summonedDemons`@57; `@65`@True |
| lieutenant: renderer scale | `LieutenantRenderer` | `public void preRender(com.mojang.blaze3d.vertex.PoseStack, ...` | 31 | `float 1.3f`@1; `@31`@True |
| lieutenant: model resources | `LieutenantModel` | `<clinit>()V` | 20 | `String textures/entity/lieutenant.png`@2; `String geo/entity/lieutenant.geo.json`@12; `@20`@True |

A seleção de overloads prefere o corpo mais longo quando um fragmento de método é compartilhado. A presença de um token é checagem de bytecode, não prova de aceitação de efeito em runtime.

## 4. Tabelas de loot de entidade

As quatro tabelas `data/acolyte/loot_table/entities/*.json` foram lidas do JAR como dados. Valores de `count`, `quality` e `chance` são **entradas** dos number providers/vanilla; não são drops garantidos nem nível fixo de spell.

| Tabela | Pools e entradas verificadas |
|---|---|
| `demon_archer.json` | 2 pools, 1 roll cada, `bonus_rolls=0`; essência arcana do host com `uniform` 0–4 + `enchanted_count_increase` 0–1; scroll do host com `randomize_spell` quality 0–0,3 e condição killed-by-player + chance com looting; chifre de demônio com `set_count` uniform 0–0,5. Scroll e chifre são entradas alternativas da mesma pool. |
| `demon_mage.json` | Mesma forma de duas pools: essência 0–4 + looting 0–1; scroll quality 0–0,3 com killed-by-player e chance dependente de looting; chifre uniform 0–0,5. |
| `demon_warrior.json` | Mesma forma de duas pools: essência 0–4 + looting 0–1; scroll quality 0–0,3 com killed-by-player e chance dependente de looting; chifre uniform 0–0,5. |
| `lieutenant.json` | 3 pools; essência `uniform` 0–8 + looting 0–1; scroll quality 0,25–0,85 com killed-by-player e chance com looting, ou `dark_horn` uniform 1–1,2 como alternativas; terceira pool com `rolls` 1–3 delegando a `irons_spellbooks:magic_items/good_ink`. |

Para as três tabelas de demônio, a chance de scroll é `0,25` sem encantamento e, com `looting`, base `0,1` acrescida de `0,05` por nível acima do primeiro. O mesmo formato de chance aparece na tabela do Lieutenant. Nenhuma tabela fixa um ID de spell Acolyte.

## 5. Limites, autoridade e validação

A cadeia causal destas fichas para em limites comprovados: `AbstractSpellCastingMob`, `WizardAttackGoal`, `SpellBarrageGoal`, `ProjectileUtil.getMobArrow`, `Mob.checkMobSpawnRules`, sistema de loot vanilla/NeoForge e animações do geckolib/Iron's. Acolyte controla identidade, atributos-base, composição de goals, counters de IA, filtros de alvo/aliança, algum dano de entrada, persistência local e parâmetros de aquisição. Iron's mantém spells, mana, cast e produtos; vanilla/NeoForge resolve colisão, dano final, spawn e loot. Black Arcana mantém o runtime próprio e `WorldEffectPolicy`.

Não há hook mutador homologado, implementação na `main`, QA física, homologação de perk, promoção de Stage ou cópia de código/assets. Um contador de IA não é cooldown de spell; um pedido de cast não é efeito aceito; um pacote de animação não é ID de spell; um reset de `invulnerableTime` não é confirmação de dano.

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Conflito de licença (ARR nos publishers vs. MIT no TOML) permanece registrado sem inferir permissão de redistribuição. Spawn em jogo, cast real, colisão de projétil, dano final, recrutamento, reload, datapacks, multiplayer e proteção continuam `NOT_TESTED`.

## 6. Apêndice — SHA-256 dos recursos citados

Todos os **51 recursos** abaixo foram localizados no JAR SHA-exato (`73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`); **0 ausentes**. O script `verify_entity_resources.py` valida que cada caminho citado neste dossiê e nas fichas aparece nesta tabela e confere o hash contra o JAR.

| Recurso | Bytes | SHA-256 |
|---|---:|---|
| `assets/acolyte/animations/horn_merchant.animation.json` | 9044 | `d63e045c36cbf243d034a68a48e537e9ae5fb47609ab0d096607d570c8a37d51` |
| `assets/acolyte/geo/entity/horn_merchant.geo.json` | 2503 | `bc91a91225e102a339e51ef08ac5b73d628a18c6b246a00bf47714627bafb463` |
| `assets/acolyte/geo/entity/lieutenant.geo.json` | 8291 | `74709df0563703601b587e11f54f6b1c2b619e7ac3a99bd97dc47ed5f4067583` |
| `assets/acolyte/textures/entity/generic_skin/desert/demon0.png` | 2804 | `10801ac2e5ac07165a1a9947fa68ba508f2854a5ee2d879d8a8b1b1a7b0f1cc9` |
| `assets/acolyte/textures/entity/generic_skin/desert/demon1.png` | 2764 | `b29ac529e7c984bb67d1b5f08666961d191c3e385d8ba57298d927b0fb157676` |
| `assets/acolyte/textures/entity/generic_skin/desert/demon2.png` | 2860 | `7c3a6c1ea925945d0dcbb7af3c74e90f52b932b95e159ef3fbe0daebf5cb66e5` |
| `assets/acolyte/textures/entity/generic_skin/desert/human0.png` | 2819 | `a4f96e6a567c7dbc8252638a00d1679398e720c57c1f158c26660aa10ef27313` |
| `assets/acolyte/textures/entity/generic_skin/desert/human1.png` | 2784 | `157e6b814799aa135b1cee6df3634d6325585e57c8f21ed306b9fdfbcb8c77bd` |
| `assets/acolyte/textures/entity/generic_skin/desert/human2.png` | 2873 | `fb953db46f67dc3eb5b4704199d091b9744fc1791ccb3527c342725a8937a965` |
| `assets/acolyte/textures/entity/generic_skin/jungle/demon0.png` | 3287 | `d2f2670f2a42057d68b784918c5107d455fde60add87a6932b364fb1358e4132` |
| `assets/acolyte/textures/entity/generic_skin/jungle/demon1.png` | 3099 | `852eb14f57dd5642d1db95c2aab7260e1c665df63c3db729181a908552e7e6e8` |
| `assets/acolyte/textures/entity/generic_skin/jungle/demon2.png` | 3343 | `b006794929101ac28842a4bf14e19260801cd0bfabbae9b6cce4358a6d0c76b3` |
| `assets/acolyte/textures/entity/generic_skin/jungle/human0.png` | 3289 | `9785b623b618ff886d61db64d25c8735948fc457edd5a4fc45fb76ae3be7bc90` |
| `assets/acolyte/textures/entity/generic_skin/jungle/human1.png` | 3097 | `9363e3198514f3d17d5634a7f035da2f99ff5bbcb9f337fd56681f8cb8df70ea` |
| `assets/acolyte/textures/entity/generic_skin/jungle/human2.png` | 3356 | `a581deb42e385a832571929611083ee64b59424018b93b3b0cfae0545bbd7550` |
| `assets/acolyte/textures/entity/generic_skin/plains/demon0.png` | 3083 | `a7677950b1e2b88e72f532538fbd399a09a3dbf786a13f9d4f202d9a825ae346` |
| `assets/acolyte/textures/entity/generic_skin/plains/demon1.png` | 2859 | `1b85770c6611a55c7872cab07d750e79b121e8a397348358ec93a71be8e3108f` |
| `assets/acolyte/textures/entity/generic_skin/plains/demon2.png` | 3192 | `f33dba7287464d65e90297b60b4c15512ee2f14d251b8925594580f0366f7799` |
| `assets/acolyte/textures/entity/generic_skin/plains/human0.png` | 3129 | `3aa661c751efea46ee620d823bb6be110735e13bf55e6d05e38f3639705cf9bb` |
| `assets/acolyte/textures/entity/generic_skin/plains/human1.png` | 2894 | `c4db86ebbf6c986fd293bb888672abaf99d1ba709fbc53636f2ac0793c738bb0` |
| `assets/acolyte/textures/entity/generic_skin/plains/human2.png` | 3162 | `7c00e8527d329f370e4b989175b24cad1923f0e0afb2046a4e0e1a670f5e0425` |
| `assets/acolyte/textures/entity/generic_skin/savanna/demon0.png` | 3387 | `0ce92dc03a22f0a1ef33699accae1ce0ef54e4a4b195bbeffb88e4646b404042` |
| `assets/acolyte/textures/entity/generic_skin/savanna/demon1.png` | 3233 | `8498e055ced8e6ae20c2069a6aa3be9708a260ee221abc5c7c7508ba23b8e814` |
| `assets/acolyte/textures/entity/generic_skin/savanna/demon2.png` | 3397 | `10b78cad4f0141d4faa95b59ca4b329e7517d8a48002a580e58dcd7db68203fa` |
| `assets/acolyte/textures/entity/generic_skin/savanna/human0.png` | 3385 | `6917e92edfbcdc1a53e766b1ac40e587be8c1d717cfa8c23dfbf552a6c8e338f` |
| `assets/acolyte/textures/entity/generic_skin/savanna/human1.png` | 3222 | `fd3970237e57212eb07669c6f644a7e1c09ef846728d010b52832b8acfc4fb92` |
| `assets/acolyte/textures/entity/generic_skin/savanna/human2.png` | 3390 | `b1489a13131d550b68bbeb7d7d135ae85d8c41019b7e1efcbe67067a713c5c7a` |
| `assets/acolyte/textures/entity/generic_skin/snowy/demon0.png` | 3497 | `9f1b8cdc37704c5f4abf78bd9a429aa0ab8ae55e244e26fb46e7976d756e3242` |
| `assets/acolyte/textures/entity/generic_skin/snowy/demon1.png` | 3360 | `a6d5e11e8ec04f78a642ef4d3faff9432f9fe6d88c27cbff15b274ccd6c8ebfc` |
| `assets/acolyte/textures/entity/generic_skin/snowy/demon2.png` | 3570 | `3501dfd866188c01e30c855440aea58f93a955a02726e0062e29183ec12af3ee` |
| `assets/acolyte/textures/entity/generic_skin/snowy/human0.png` | 3517 | `f2497659e3b0ff3dd060e595405b55f2371f74f8f26a334aa6c42603234f3ac6` |
| `assets/acolyte/textures/entity/generic_skin/snowy/human1.png` | 3356 | `9480af74c262abc5f8c200d5ce756ce5983651646861efa80590535144381013` |
| `assets/acolyte/textures/entity/generic_skin/snowy/human2.png` | 3559 | `062019709cce0a43c26b1f91b5493d186bd533f7180e4314db21cd2bbad969ff` |
| `assets/acolyte/textures/entity/generic_skin/swamp/demon0.png` | 3328 | `c70389e5a1be37f1fc08d13cf04815d272d93325aeba4d8a28506c73290d8484` |
| `assets/acolyte/textures/entity/generic_skin/swamp/demon1.png` | 3138 | `509cd4c8e04f32dfdef4bef2b969c00fb432e50493dd56d8147522c866199ab2` |
| `assets/acolyte/textures/entity/generic_skin/swamp/demon2.png` | 3428 | `dabd292b269ee31b7be19b1b0ddf832a6aef63d21efebab58eda78791711c222` |
| `assets/acolyte/textures/entity/generic_skin/swamp/human0.png` | 3348 | `0c71b0c77bce1b19b855e99da21fd8c8e645dbb68058065ab7f32be1612f0b62` |
| `assets/acolyte/textures/entity/generic_skin/swamp/human1.png` | 3158 | `7685e6ed5f31469438e977010a87fa2375311c82751953bd677b8e7bf8f1cedd` |
| `assets/acolyte/textures/entity/generic_skin/swamp/human2.png` | 3444 | `56efa5d49c3a18a5554d64230fbde19e0901c77db3e1215ac86e9009e504083e` |
| `assets/acolyte/textures/entity/generic_skin/taiga/demon0.png` | 3433 | `784fbdc586086cbc5d40da236354333cf8882f83e592e46e4853ec2a6fb80a2a` |
| `assets/acolyte/textures/entity/generic_skin/taiga/demon1.png` | 3223 | `cd2510d63ba0a84fc45d6c31ecaefc8e62aa6717bd1e00dfae93d7894076e4b3` |
| `assets/acolyte/textures/entity/generic_skin/taiga/demon2.png` | 3416 | `022422f44bb76820a4508fedb25f5e93af0fdaf6dfa5a29f28245b931fdedf10` |
| `assets/acolyte/textures/entity/generic_skin/taiga/human0.png` | 3425 | `31e445a5b7aa716db8c62fcc53fa3455c3b4331373c5fded28210677b763ee92` |
| `assets/acolyte/textures/entity/generic_skin/taiga/human1.png` | 3217 | `7be3c9e5d6694e311ad97ba47f8c5b41ed205d8f7f2c1130988d4464966b7f61` |
| `assets/acolyte/textures/entity/generic_skin/taiga/human2.png` | 3403 | `b298f4d8f1ca41823c1f60cdd2a298c3058350f8cebf79a3aa11a7c95963e28a` |
| `assets/acolyte/textures/entity/horn_merchant.png` | 5982 | `35247946be951803b33a9b0f278258e9dc86aea7ee9a7890b94f22cae2a8d4dc` |
| `assets/acolyte/textures/entity/lieutenant.png` | 3826 | `b8504017978d09f78bdcad653d3f6ef438b0fa282e93007b6f32f09151a674f8` |
| `data/acolyte/loot_table/entities/demon_archer.json` | 2145 | `c6838e571f7eab0df5d01f748d0da779e2b57e65e2b763fb14f26b31a3a578b8` |
| `data/acolyte/loot_table/entities/demon_mage.json` | 2145 | `c6838e571f7eab0df5d01f748d0da779e2b57e65e2b763fb14f26b31a3a578b8` |
| `data/acolyte/loot_table/entities/demon_warrior.json` | 2145 | `c6838e571f7eab0df5d01f748d0da779e2b57e65e2b763fb14f26b31a3a578b8` |
| `data/acolyte/loot_table/entities/lieutenant.json` | 2378 | `051a05a6ced55704ac5d11e6b1b1ae3459b823eeaa933243f27cf2128d8518b7` |

As 42 texturas `generic_skin` são identidades de resource, não novas entidades, spells ou loadouts. As quatro loot tables e os assets de merchant/lieutenant são superfícies de aquisição/apresentação, sem efeito mágico próprio.
