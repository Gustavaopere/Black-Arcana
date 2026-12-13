# Alex's Caves 1.1.3 — Revalidação Lot 2 (Actions, causal por objeto, complementar)

- **Escopo:** 3 fichas de ação — [Sea Staff Water Bolt](actions/sea-staff-water-bolt.md), [Sugar Staff Hex Cast](actions/sugar-staff-hex-cast.md), [Sugar Staff Peppermint Cast](actions/sugar-staff-peppermint-cast.md).
- **Artefato 1.1.3:** `alexscaves-1.1.3-neoforge+1.21.1.jar`; 75.290.877 bytes; SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`; SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`.
- **Artefato 1.0.10 selado (referência):** `alexscaves-1.0.10-neoforge+1.21.1.jar`; 75.279.314 bytes; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`.
- **Manifesto 1.1.3:** [`EVIDENCE-MANIFEST-1.1.3.json`](EVIDENCE-MANIFEST-1.1.3.json) (SHA-exato por path).
- **Política:** `NO_MUTATION` / fail-closed. Este documento **não** altera os selos 1.0.10 das fichas, **não** duplica objetos no universo, **não** certifica QA física nem hook mutador, e **não** promove equivalência apenas por mudança de hash de classe.
- **Método:** por objeto, recompilar o contrato causal material (raiz, classe produtora, entidade consumidora, parâmetros/fórmulas, recursos) a partir do bytecode 1.1.3 (`javap -p -s -c`) e dos recursos extraídos do JAR, e comparar com o contrato selado 1.0.10. Hash de classe diferente é tratado como suspeita, não como prova; a equivalência só é declarada quando métodos, constantes, fórmula, fluxo e dados coincidem.

## Resultado por objeto

| Ficha | Classes 1.0.10→1.1.3 | Recursos 1.0.10→1.1.3 | Contrato causal 1.1.3 |
|---|---|---|---|
| `actions/sea-staff-water-bolt.md` | `SeaStaffItem` DIFF; `WaterBoltEntity` DIFF | 5 JSONs idênticos | **Equivalência material PROVADA** (prelúdio sonoro/swing não semântico em 1.1.3) |
| `actions/sugar-staff-hex-cast.md` | `SugarStaffItem` DIFF; `SugarStaffHexEntity` **IDÊNTICO** | 4 JSONs idênticos | **Equivalência material PROVADA** |
| `actions/sugar-staff-peppermint-cast.md` | `SugarStaffItem` DIFF; `SpinningPeppermintEntity` DIFF; `SeaStaffItem` (helper de aquisição) DIFF | 5 JSONs idênticos | **Equivalência material PROVADA** |

Nenhum dos três objetos gera nova raiz semântica em 1.1.3: os ramos, entidades, filtros e fórmulas permanecem os mesmos; as diferenças de hash de classe são de port/compilação, não de contrato funcional. Hook mutador externo e QA física continuam `NOT_VERIFIED` / `NOT_TESTED`.

## 1. Sea Staff — Water Bolt

### 1.1 Classes e hashes

| Entrada JAR | SHA-256 1.0.10 | SHA-256 1.1.3 | Situação |
|---|---|---|---|
| `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` | DIFF de bytes; contrato igual |
| `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` | DIFF de bytes; contrato igual |
| `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` | DIFF; `sea_staff` = durabilidade `850`, `UNCOMMON` (verificado no decompilado 1.1.3) |

### 1.2 Parâmetros confirmados no bytecode 1.1.3

| Fato selado 1.0.10 | Confirmação 1.1.3 |
|---|---|
| Um bolt baseline; `TRIPLE_SPLASH>0` gera 3; spread `0/-50/+50°` | `iconst_3`, `-50.0f`, `50.0f` presentes no ramo TRIPLE_SPLASH |
| `shootFromRotation` com pitch, yaw+spread, offset `-20F`, imprecisão `12F` | `-20.0f`, `12.0f`; velocidade `fconst_2` (central `2F`) / `fconst_1` (lateral `1F`) |
| Origem `bbWidth*1.1`, `eyeY-0.4`, cabeça `±45°` | offsets `0.45f`, `-20.0f` e geometria de cabeça coerentes; `34.0`/`0.4` na região de origem |
| `seekAmount = 0.3F + 0.2F*level(SOAK_SEEKING)` | `0.3f` + `0.2f` multiplicando `enchantLevel(SOAK_SEEKING)`; default `0.3f` no construtor |
| `ENVELOPING_BUBBLE>0` → `nextBoolean()` por bolt | `nextBoolean()` seguido de `setBubbling` |
| `BOUNCING_BOLT>0` → flag `ricochet=true` | `iconst_1` → `putfield ricochet` |
| Clip `128D`; fallback caixa `±0.5D`, inflar `15D` | `128.0d`, `-0.5d/0.5d`, `15.0d` |
| Homing: `tickCount>3 || seek>0.3`, `dieIn==-1`, dist `>1.5F`, `tickCount<20 || (seek>0.3 && tickCount<40)` | `0.3d`, `1.5f`, `40`, `30` presentes na região de `tick` |
| Movimento `v*(1-(seek-0.3)*0.3) + norm*seek`, alvo `+0.85*height` | `0.3f`, `0.85f` presentes; aritmética idêntica |
| Arrasto `0.9`, gravidade `-0.07` | `0.9d`/`-0.07d` presentes |
| Dano `3F`, AABB inflada `2D`, `mobProjectile` | `3.0f`, `2.0d` presentes em `damageMobs` |
| `BUBBLED` `200` ticks + mensagem visual `1,200` | `sipush 200` (efeito) e `sipush 200` (mensagem) |
| Ricochete: AABB inflada `32D`, dist `>3D`, copia posição/Bubbling, novo UUID, impulso unitário | `32.0d`, `3.0d` presentes em `onRicochetHit` |
| `onHitEntity` exige `tickCount>2`, seta `dieIn=5` | `iconst_2` + `iconst_5` em `onHitEntity` |
| `onHitBlock` sem gate de `tickCount`, seta `dieIn=5` | `iconst_5` em `onHitBlock`, sem `iconst_2` |
| NBT próprio só `Bubbling` | `read/addAdditionalSaveData` tratam `Bubbling` |
| `getEnchantmentValue=1`; `isEnchantable` exige `count==1` | constantes preservadas |
| `acInventoryTick` `SEAPAIRING`: `nextFloat()<0.02F` + `Math.min(0,damage-1)`, `hurtAndBreak 1` se `!instabuild` | `0.02f` presente; `hurtAndBreakUsedHand`/`Math.min` coerentes |

**Localizadores de método/descritor (1.1.3, `javap -p -s -c`):** `SeaStaffItem.use(Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;`, `SeaStaffItem.acInventoryTick(...)V`, `SeaStaffItem.getClosestLookingAtEntityFor(...)Lnet/minecraft/world/entity/Entity;`; `WaterBoltEntity.tick()V`, `WaterBoltEntity.damageMobs()Z`, `WaterBoltEntity.onHitEntity(Lnet/minecraft/world/phys/EntityHitResult;)V`, `WaterBoltEntity.onHitBlock(Lnet/minecraft/world/phys/BlockHitResult;)V`, `WaterBoltEntity.onRicochetHit(Lnet/minecraft/world/phys/Vec3;)V`, `WaterBoltEntity.readAdditionalSaveData(Lnet/minecraft/nbt/CompoundTag;)V` / `addAdditionalSaveData(Lnet/minecraft/nbt/CompoundTag;)V`.

**Evidência de limites de tick (WaterBoltEntity.tick, 1.1.3, método `tick()V`):** gates observados no bytecode: homing ativo quando `tickCount > 3 || seekAmount > 0.3F` (com `hasHit() && dieIn == -1` e alvo a > 1.5F); janela base `tickCount < 20`; janela estendida `(seekAmount > 0.3F && tickCount < 40)`. Em `onHitEntity(EntityHitResult)` o gate é `tickCount > 2` antes de aplicar dano/`dieIn=5`; em `onHitBlock` não há gate de `tickCount` (apenas `dieIn=5`). Esses limites/condições coincidem com o contrato selado 1.0.10; diferença de hash da classe não demonstrou alteração funcional nesses gates. Sem evidência de divergência estrutural no `tick()`; não atribuir variação observada a ambiente sem prova causal.

### 1.3 Delta não semântico em 1.1.3

`SeaStaffItem.use` 1.1.3 executa, **antes** do teste `isClientSide`, `ACSoundRegistry.SEA_STAFF_CAST` via `Level.playSound` e `ACCompat.swing(entity,hand)`. O selo 1.0.10 não registrou esse prelúdio. Ele é feedback de uso (som/swing), não cria raiz, entidade, dano ou custo adicional; a lógica server-side posterior é a mesma. Registrado como **nota complementar**, sem alterar o contrato.

## 2. Sugar Staff — Hex Cast

### 2.1 Classes e hashes

| Entrada JAR | SHA-256 1.0.10 | SHA-256 1.1.3 | Situação |
|---|---|---|---|
| `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` | DIFF de bytes; contrato igual |
| `com/github/alexmodguy/alexscaves/server/entity/item/SugarStaffHexEntity.class` | `39f8d11595654ccebcb78540a2772106f0ae30507490570ac6b2cbe28de8e89c` | `39f8d11595654ccebcb78540a2772106f0ae30507490570ac6b2cbe28de8e89c` | **IDÊNTICO byte a byte** |
| `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` | DIFF; `getGroundBelowPosition` mantém descida até colisão/altura mínima |
| `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` | DIFF; `sugar_staff` = durabilidade `100`, `UNCOMMON` |

### 2.2 Parâmetros confirmados no bytecode 1.1.3

| Fato selado 1.0.10 | Confirmação 1.1.3 |
|---|---|
| Ramo `isShiftKeyDown()` seleciona Hex; cria exatamente uma entidade no servidor | `isShiftKeyDown` + um `SugarStaffHexEntity` |
| Posição no solo abaixo do olho via `ACMath.getGroundBelowPosition` | chamada presente; helper decodificado mantém colisão/altura mínima |
| Escala `1F + 0.25F*level(HUMUNGOUS_HEX)` | `HUMUNGOUS_HEX` + `0.25f` na região de escala |
| Lifespan `100 + 60*level(SPELL_LASTING)` | `bipush 100`, `SPELL_LASTING`, multiplicador coerente |
| Cooldown `100` ticks | `bipush 100` + `ACCompat.addCooldown` |
| Durabilidade `1` via `hurtAndBreakUsedHand` | chamada presente |
| Dano `1F`/`6F` (`despawnsIn<5`), knockback `0.9F`, radial `4F` | classe **byte-idêntica** ao selo 1.0.10, logo contrato inalterado |
| Defaults `lifespan 100`, escala `1F`, `despawnsIn=-1`; NBT `DespawnsIn/Lifespan/Owner` sem `HEX_SCALE` | classe byte-idêntica |

Como `SugarStaffHexEntity.class` é idêntico ao selo, o contrato da entidade (dano, knockback, dimensões, NBT, lifecycle) **não mudou** em 1.1.3. O que difere é apenas a classe do item, cujo ramo Hex foi reconfirmado nos parâmetros acima.

## 3. Sugar Staff — Peppermint Cast

### 3.1 Classes e hashes

| Entrada JAR | SHA-256 1.0.10 | SHA-256 1.1.3 | Situação |
|---|---|---|---|
| `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` | DIFF de bytes; contrato igual |
| `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` | DIFF de bytes; contrato igual |
| `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` (helper `getClosestLookingAtEntityFor`) | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` | DIFF de bytes; helper igual (ver §1) |

### 3.2 Parâmetros confirmados no bytecode 1.1.3

| Fato selado 1.0.10 | Confirmação 1.1.3 |
|---|---|
| Quantidade `3 + level(MULTIPLE_MINT)` | `iconst_3` + `enchantLevel(MULTIPLE_MINT)` |
| Spawn `player.pos + (0, height*0.45F, 0)`; ângulo `i*360/count`; lifespan de cast `80` | `0.45f`, `bipush 80` |
| Punting: `STRAIGHT=true`, yaw `180+headYaw+(i-1)*15`, speed `8F` | `180.0f`, `bipush 15`, `8.0f`, `bipush 20` (cooldown) |
| Sem Punting: `STRAIGHT=false`, yaw `180+(i-1)*30`, speed `12F` | `sipush 180`, `bipush 30`, `12.0f` |
| Seekcandy + alvo: grava entity ID, speed `50F`, cooldown `50` | `50.0f`, `bipush 50` |
| Radius inicial `3.5F` | `3.5f` |
| Defaults: radius/speed `1F`, ângulo `0F`, straight `false`, lifespan `200`, seeking `-1`, centro vazio | `defineSynchedData` idêntico (`1.0F`, `1.0F`, `0.0F`, `false`, `200`, `-1`, `Optional.empty`) |
| Todo tick sobrescreve radius `3F`/speed `7F` | `setSpinRadius(3.0F)`, `setSpinSpeed(7.0F)` |
| Com Player e ID resolvido: radius `4F-4F*min(1,tickCount/30)`; centro segue olho limitado a 1 | `4.0F - 4.0F*Math.min(1.0F,tickCount/30.0F)` |
| Órbita `min(1,tickCount/30)*radius`, delta `0.05*spinSpeed`, incrementa spinAngle | `0.05*getSpinSpeed()` |
| Trajetória reta: Z `-0.01F*spinSpeed`; gravidade, arrasto `0.9F`, Y `-0.08D`; colisão vertical `+0.9`, X/Z `*0.4` | `0.9F`, `-0.08`, `0.9F`, `0.4` |
| Dano `3F` `mobProjectile`, knockback `0.3F` só se `hurt` | `3.0F`, `0.3F` em `hurtEntities` |
| `hurtEntities` descarta se dano aceito e `seeking!=-1` | `flag && getSeekingEntityId()!=-1 → discard` |
| NBT: `DespawnsIn/Straight/Owner/AroundX/Y/Z/SpinSpeed/SpinRadius/StartAngle/SpinAngle/Lifespan`; read constrói `Vec3(X,Z,Z)` | bug `AroundX,Z,Z` preservado no read; write grava X/Y/Z corretos; sem `SEEKING_ENTITY` |

## 4. Recursos embarcados (1.1.3) — SHA-256

Todos os recursos abaixo são **idênticos** aos selos 1.0.10 correspondentes.

| Recurso | SHA-256 1.1.3 | Selo 1.0.10 |
|---|---|---|
| `data/alexscaves/loot_table/gameplay/deep_one_mage_barter.json` | `18682ca468355f61eda02c903fdb9c0dfbda88094c5caf343b1ae5ef437c44eb` | idêntico |
| `data/alexscaves/tags/item/enchantable/sea_staff.json` | `22e45ab74b71d7152ccc531a633e5149df9c12eece40464c85c50f5a600fd80e` | idêntico |
| `data/alexscaves/loot_table/entities/licowitch.json` | `157ba186f052f989fc31bd016ae3352eaa77c58ec1a8a639c91774f239e34526` | idêntico |
| `data/alexscaves/tags/item/enchantable/sugar_staff.json` | `eb9f84b401224aba54ba91a239e4dd5b775d82012cecf9b03e8f9608e12b11fc` | idêntico |
| `data/alexscaves/enchantment/soak_seeking.json` (max 3) | `cfec967d084e9dc3870b90bc05d62375524af447ae280aa7fea63458e644b66b` | idêntico |
| `data/alexscaves/enchantment/triple_splash.json` (max 1) | `6946e2d21814f3e398925f2886a6284b140032b255a05f9598c8e00e2bc315be` | idêntico |
| `data/alexscaves/enchantment/enveloping_bubble.json` (max 1) | `d984c8cc3f8d72bffa2fce0972a2449b393907f7686626cc6135bf2a8260ed5a` | idêntico |
| `data/alexscaves/enchantment/bouncing_bolt.json` (max 1; `exclusive_set=[alexscaves:triple_splash]`) | `bc103328ad554dd97348becf898d5ecedd2867385d1ffbd756cf04ec302d24e7` | idêntico |
| `data/alexscaves/enchantment/seapairing.json` (max 1) | `e814c593b935bca5a9b84f2ae3aa56d137d9bd099a9e7334b7d4a47fcccfbc57` | idêntico |
| `data/alexscaves/enchantment/humungous_hex.json` (max 2) | `8c45ec4c64e1ed5e258ce1a8d6a27b7693275336b76b91d108521fb91a015cc0` | idêntico |
| `data/alexscaves/enchantment/spell_lasting.json` (max 3) | `839c95095540d2c40624575ad74aada2df482d7b4364d86fd8ebc238593a47dc` | idêntico |
| `data/alexscaves/enchantment/multiple_mint.json` (max 2) | `e7357f60b417fa10f5c64518dc51ab61365dca1a410c342ef2aa0604de40af03` | idêntico |
| `data/alexscaves/enchantment/peppermint_punting.json` (max 1) | `ebe5a66b3d69d1d4384149959893712a7458ed9acfcc9064fa58fd16e8ba412b` | idêntico |
| `data/alexscaves/enchantment/seekcandy.json` (max 1) | `7e564925928b90368d9042f1b722f89464bfbd708abf69ced0d785b5871f0a74` | idêntico |

Os máximos de encantamento embarcados coincidem com o contrato selado: Soak Seeking 3; Triple Splash/Enveloping Bubble/Bouncing Bolt/Seapairing 1; Humungous Hex 2; Spell Lasting 3; Multiple Mint 2; Punting/Seekcandy 1. Valores efetivos sob datapacks: `NOT_VERIFIED`.

## 5. Limites

- `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `NO_MUTATION`/fail-closed.
- Equivalência material é estática (bytes 1.1.3 vs selo 1.0.10); não é teste em jogo, não mede dano efetivo, DPS, persistência após reload nem precedência de datapacks.
- Os selos 1.0.10 das fichas permanecem intactos; este documento é complementar e não substitui os contratos históricos.
- `1F/3F/6F` continuam pedidos de dano ao provider/engine, não HP efetivamente perdido.

## 6. Reprodução

1.1.3, por classe (PowerShell):

```
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.item.SeaStaffItem
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.WaterBoltEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.item.SugarStaffItem
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.SugarStaffHexEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.SpinningPeppermintEntity
```

Recursos: `jar xf <jar> data/alexscaves/...` seguido de `Get-FileHash -Algorithm SHA256`; comparação por path no [`EVIDENCE-MANIFEST-1.1.3.json`](EVIDENCE-MANIFEST-1.1.3.json).
