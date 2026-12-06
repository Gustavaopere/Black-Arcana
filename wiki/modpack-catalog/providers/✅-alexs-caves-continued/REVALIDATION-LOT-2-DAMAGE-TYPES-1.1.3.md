# Alex's Caves 1.1.3 — Revalidação Lot 2 (Damage Types, causal por objeto, complementar)

- **Escopo:** 6 fichas de tipo de dano — [Dark Arrow](damage-types/dark-arrow.md), [Desolate Dagger](damage-types/desolate-dagger.md), [Forsaken Sonic Boom](damage-types/forsaken-sonic-boom.md), [Gumball](damage-types/gumball.md), [Spirit Dinosaur](damage-types/spirit-dinosaur.md), [Tremorzilla Beam](damage-types/tremorzilla-beam.md).
- **Artefato 1.1.3:** `alexscaves-1.1.3-neoforge+1.21.1.jar`; 75.290.877 bytes; SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`; SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`.
- **Artefato 1.0.10 selado (referência):** `alexscaves-1.0.10-neoforge+1.21.1.jar`; 75.279.314 bytes; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570` (ausente do disco; selo histórico é a autoridade).
- **Manifesto 1.1.3:** [`EVIDENCE-MANIFEST-1.1.3.json`](EVIDENCE-MANIFEST-1.1.3.json) (SHA-exato por path; recursos em `data`, classes em `classes`).
- **Política:** `NO_MUTATION` / fail-closed. Este documento **não** altera os selos 1.0.10 das fichas, **não** duplica objetos no universo, **não** certifica QA física nem hook mutador, e **não** promove equivalência apenas por mudança de hash de classe.
- **Método:** por objeto, recompõe-se o tipo de dano (JSON), a factory (`ACDamageTypes`) e a cadeia causal do consumidor (`javap -p -s -c`). Compara-se:
  1. hash do JSON e das tags de dano;
  2. hash de `ACDamageTypes.class`;
  3. callsite da factory (offset/opcode/símbolo) e parâmetros do consumidor;
  4. âncoras de instrução na ordem original do selo, com offset exato quando possível.

  Hash diferente de classe é suspeita, não prova. A equivalência de fluxo só é declarada quando todas as âncoras de instrução do selo reaparecem na mesma ordem e os operandos/constantes materiais coincidem. Deltas encontrados são registrados mesmo quando o efeito líquido se mantém.

## Resultado por objeto

| Ficha | JSON do tipo de dano | `ACDamageTypes.class` | Consumidor(es) 1.0.10 → 1.1.3 | Contrato 1.1.3 |
|---|---|---|---|---|
| `dark-arrow` | **IDÊNTICO** `a8c5a9d4…` | **IDÊNTICO** `389fb88f…` | `DarkArrowEntity` DIFF; factory @37 preservada | **Contrato de dano preservado**; delta de pickup documentado em §1 |
| `desolate-dagger` | **IDÊNTICO** `a8c5a9d4…` | **IDÊNTICO** `389fb88f…` | `DesolateDaggerEntity` DIFF; 20/20 métodos com âncoras exatas; factory @339 preservada | **Equivalência material provada** |
| `forsaken-sonic-boom` | **IDÊNTICO** `1a8c19b6…` | **IDÊNTICO** `389fb88f…` | `ForsakenAttackGoal` **IDÊNTICO** `48cfdd6c…`; `ForsakenEntity` **IDÊNTICO** `72981b25…`; factories @108/@576 preservadas | **Equivalência material provada por hash** |
| `gumball` | **IDÊNTICO** `70b62fe5…` | **IDÊNTICO** `389fb88f…` | `GumballEntity` DIFF; 29/29 métodos com âncoras exatas; `GumbeeperEntity` **IDÊNTICO** `6a24f05a…`; factory @86 preservada | **Equivalência material provada** (só índices de constant pool) |
| `spirit-dinosaur` | **IDÊNTICO** `82db1eed…` | **IDÊNTICO** `389fb88f…` | `DinosaurSpiritEntity` DIFF; 32/32 métodos com âncoras exatas; `ExtinctionSpearEntity` **IDÊNTICO** `084a315c…`; factories @131/@58 preservadas | **Equivalência material provada** (só índices de constant pool) |
| `tremorzilla-beam` | **IDÊNTICO** `a059d2c0…` | **IDÊNTICO** `389fb88f…` | `TremorzillaEntity` DIFF; helper com âncoras exatas; 2 callsites de feixe ainda passam `20.0F` + flag de feixe; `IRRADIATED` 6000/2 preservado | **Contrato de dano preservado**; deslocamento de offsets em `tickBreath` documentado em §6 |

Nenhum dos seis tipos de dano mudou de JSON, tag nativa inventariada ou factory. As diferenças de classe dos consumidores ficam delimitadas abaixo. Hook mutador externo e QA física continuam `NOT_VERIFIED` / `NOT_TESTED`.

## 0. Base comum — JSONs, tags e factory

### 0.1 JSONs `data/alexscaves/damage_type/*.json`

Todos byte-idênticos ao selo ([`EXACT-RESOURCE-MANIFEST-1.0.10.json`](damage-types/EXACT-RESOURCE-MANIFEST-1.0.10.json)):

| Resource ID | SHA-256 (1.0.10 = 1.1.3) | Campos |
|---|---|---|
| `alexscaves:dark_arrow` | `a8c5a9d4d72a4c064c1b0fca923d2059eb6b718e9866fb8d19dc539bb0ffec93` | `exhaustion 0.3`, `message_id desolate_dagger`, `scaling never` |
| `alexscaves:desolate_dagger` | `a8c5a9d4d72a4c064c1b0fca923d2059eb6b718e9866fb8d19dc539bb0ffec93` | `exhaustion 0.3`, `message_id desolate_dagger`, `scaling never` |
| `alexscaves:forsaken_sonic_boom` | `1a8c19b6e54d9030fb706055906dc1598ac20dd9e2fbc5813858855310bbbf30` | `exhaustion 0.3`, `message_id forsaken_sonic_boom`, `scaling never` |
| `alexscaves:gumball` | `70b62fe5851e5cbbb630f8dfb0202018fe7184f99c4b8bb19a98e68c4ed83687` | `exhaustion 0.3`, `message_id gumball`, `scaling never` |
| `alexscaves:spirit_dinosaur` | `82db1eedb1377b9cf24f35db29f646df542da43c7d2c96896ae0bace36014eb4` | `exhaustion 0.3`, `message_id spirit_dinosaur`, `scaling never` |
| `alexscaves:tremorzilla_beam` | `a059d2c010509db8d56f984d6d403a8901d1442d0ba47eff2f009c6998b58e9a` | `exhaustion 0.3`, `message_id tremorzilla_beam`, `scaling never` |

`dark_arrow` e `desolate_dagger` compartilham conteúdo/hash, mas continuam sendo dois resource IDs distintos; os consumidores e factories permanecem separados.

### 0.2 Tags de dano

- `data/alexscaves/tags/damage_type/deep_one_ignores.json` — SHA-256 `3769b819d717cdc5f0912c76e0e21c92661dfcb452f759c0eb3992903e497aea`, **idêntico**.
- Os cinco overrides `data/minecraft/tags/damage_type/*.json` (`bypasses_cooldown`, `is_explosion`, `is_fire`, `is_projectile`, `no_impact`) não aparecem no manifesto do provider porque são namespace `minecraft`; verificação direta do ZIP 1.1.3 confirma **todos idênticos** ao selo:

| Caminho | SHA-256 1.1.3 | Selo 1.0.10 |
|---|---|---|
| `data/minecraft/tags/damage_type/bypasses_cooldown.json` | `0bc51535f4e629ac4f0654411d218781a2474a4560728c6f107bd233ed021990` | idêntico |
| `data/minecraft/tags/damage_type/is_explosion.json` | `15bd614968d8b1876e9759243cc20f09e9cbda75bfa288e221fdf45a1c5c20f5` | idêntico |
| `data/minecraft/tags/damage_type/is_fire.json` | `1941c0a1ac07556e7aebaf3ed0566ccd233f6981c1355897d8d51646f9ca688d` | idêntico |
| `data/minecraft/tags/damage_type/is_projectile.json` | `bd2df4b9538f61ab6cd1c4405397983ae4108c8fed073c7ffc726845f7d82e9e` | idêntico |
| `data/minecraft/tags/damage_type/no_impact.json` | `5e316b3d7a9078d5722ee42fbe425d78a21428b1ade839865f422dae607da0b1` | idêntico |

### 0.3 Factory — `ACDamageTypes.class`

- SHA-256 1.0.10 = 1.1.3: `389fb88f8d6e1515e3dfe7f401a728bb33629666bd2319ae7e25668f710e4ef6`.
- **Byte-idêntica**: `<clinit>` (registro dos 11 damage types) e **todas** as factories, incluindo `causeDarkArrowDamage`, `causeDesolateDaggerDamage`, `causeForsakenSonicBoomDamage`, `causeGumballDamage`, `causeSpiritDinosaurDamage` e `causeTremorzillaBeamDamage`, permanecem as mesmas em 1.1.3. Como a classe é idêntica, nenhuma factory mudou de holder, descriptor, argumentos ou `DamageSourceRandomMessages`.

Isso estabelece a metade "tipo de dano + factory" dos seis objetos. A outra metade é o consumidor, tratado por objeto.

## 1. Dark Arrow — `alexscaves:dark_arrow`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidor: `com/github/alexmodguy/alexscaves/server/entity/item/DarkArrowEntity.class`.
  - 1.0.10 `089f0a65444078ca42fc1da2d5023384314ef5f5283ddf3fe8484bf31d4136ad` → 1.1.3 `7aa5b0d768c983fd789c70581cd49d87ff103279e61ff3f2a5d43d415b986c12` (DIFF).
  - Callsite da factory em `onHitEntity(EntityHitResult)` permanece `invokestatic @37` → `ACDamageTypes.causeDarkArrowDamage`, exatamente como no selo.
- **Delta material de pickup** (fora do tipo de dano, mas dentro da entidade): em 1.1.3,
  - `getDefaultPickupItem()Lnet/minecraft/world/item/ItemStack;` — `new ItemStack(Items.ARROW)` (`new #40`, `getstatic Items.ARROW #42`, `invokespecial ItemStack.<init>`, `areturn @10`). O selo 1.0.10 registrava `getstatic ItemStack.EMPTY; areturn @3`.
  - Os construtores passam `new ItemStack(Items.ARROW)` como item de pickup ao `AbstractArrow`.
  - Novo override `protected boolean tryPickup(Player)Z` — `iconst_0; ireturn` (retorna `false`).
- **Efeito líquido:** a entidade continua **não coletável**; o override `tryPickup=false` preserva a política observada. O item padrão de pickup deixou de ser `EMPTY`, então a ficha 1.0.10 está historicamente correta para o selo e **desatualizada nesse detalhe** para 1.1.3; o contrato de tipo de dano permanece válido.

## 2. Desolate Dagger — `alexscaves:desolate_dagger`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidor: `com/github/alexmodguy/alexscaves/server/entity/item/DesolateDaggerEntity.class`.
  - 1.0.10 `f82a3f5f1cc05bbe52dfb7e3742f33c2289cbc37810b069a53b45002cfeb4351` → 1.1.3 `248727f561eeda96134f7b4613fc2801b84650cc90424c37433b5a0322a9eb4a` (DIFF).
  - **20/20 métodos selados** reaparecem com todas as âncoras e **offset exato** (`DesolateDaggerEntity`, 20 métodos, 0 âncoras ausentes).
  - Callsite da factory em `tick()`: `invokestatic @339` → `causeDesolateDaggerDamage`, idêntico ao selo.
  - O único delta de âncora em todo o fecho é `ACItemRegistry.<clinit>`: um `invokedynamic` de bootstrap (`InvokeDynamic #N:get:()...)` cujo índice mudou porque novos itens foram inseridos no registry. Não é método do consumidor nem altera fluxo de dano.
- `ACCompat.hurt(Entity,DamageSource,float)` — as 5 âncoras seladas reaparecem com offset exato; `ACPlatform` idem (1/1). `DesolateDaggerItem` e `DesolateDaggerRenderer` são **byte-idênticos**.
- **Conclusão:** equivalência material do consumidor provada.

## 3. Forsaken Sonic Boom — `alexscaves:forsaken_sonic_boom`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidores, **byte-idênticos** ao selo:
  - `com/github/alexmodguy/alexscaves/server/entity/ai/ForsakenAttackGoal.class` — `48cfdd6c370f68550d0d7af768466f99f330e8fd4f825a520411a1bc5d70fb55` (1.0.10 = 1.1.3).
  - `com/github/alexmodguy/alexscaves/server/entity/living/ForsakenEntity.class` — `72981b25b3af251b3ee66b6ef16b650997359ff94673ad500256b2d1cee0cde1` (1.0.10 = 1.1.3).
- As duas chamadas da factory em `ForsakenAttackGoal.tick()` continuam em `invokestatic @108` e `@576` → `causeForsakenSonicBoomDamage`.
- **Conclusão:** por hash de classe idêntico, o tipo de dano, o direcionamento, a área, o atraso e a origem de carga Sonic não mudaram. Nenhuma reanálise de fórmula é necessária.

## 4. Gumball — `alexscaves:gumball`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidores:
  - `GumballEntity.class` — 1.0.10 `343cc816bcb545241205a6dd1f94c34c37990273aa360bfc82c9fb9485f0f535` → 1.1.3 `809faca1621d42ef8fa04fd85fe6b6ec83aad202b2eafd2e8e571eb86fc76033` (DIFF).
    - **29/29 métodos selados** reaparecem com todas as âncoras e **offset exato**; `<clinit>` e `GumballEntity$1` também casam. As diferenças são índices de constant pool (`#N`) rearranjados, sem troca de opcode, símbolo, salto, constante literal ou ordem de fluxo.
    - Callsite da factory em `onHitEntity(EntityHitResult)`: `invokestatic @86` → `causeGumballDamage`, idêntico.
  - `GumbeeperEntity.class` — **IDÊNTICO** `6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c`.
  - `ShotGumItem`, `LicowitchEntity`, `PossessedByLicowitch`, `ShotGumItem` e a rede de atualização permanecem byte-idênticos; `ACCompat` difere por hash, mas as **13/13** âncoras usadas no fecho reaparecem com offset exato.
  - Deltas de âncora fora do consumidor: `ACItemRegistry.<clinit>` (bootstrap `invokedynamic` reindexado) — não semântico.
- **Conclusão:** equivalência material do consumidor provada; `GumballEntity` é instrução-idêntica em offset, apenas com permutação de constant pool.

## 5. Spirit Dinosaur — `alexscaves:spirit_dinosaur`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidores:
  - `DinosaurSpiritEntity.class` — 1.0.10 `c4f6bbf7dab4aeeb2abd5b8cd227759d2ea1692115d1b3d14b62598a0b3900d7` → 1.1.3 `e14c1c1f64ee88e796fb2269e5c0a6d512a3a2b77a7a9a07fd3d350b722837ba` (DIFF).
    - **32/32 métodos selados** reaparecem com todas as âncoras e **offset exato**; `DinosaurSpiritEntity$DinosaurType` também casa. Só índices de constant pool mudam.
    - Callsite da factory em `tickTremorsaurus(Player)`: `invokestatic @131` → `causeSpiritDinosaurDamage`, idêntico.
  - `ExtinctionSpearEntity.class` — **IDÊNTICO** `084a315c5a63dabc8c6ff1bc91ad008b0b2374e4d7f953bf3692c77394093774`; callsite em `onHitEntity`: `invokestatic @58`, idêntico.
  - `ExtinctionSpearItem`, `TephraExplosion`, `ACRepairableItem`, `ACDeferredRegister`, `ACRegistryIds`, `ACIdFactories` — **byte-idênticos**. `SpearItem` DIFF, mas 12/12 âncoras com offset exato; `ACTagRegistry` DIFF, mas âncoras OK.
  - Delta de âncora fora do consumidor: `ACItemRegistry.<clinit>` (bootstrap `invokedynamic` reindexado).
- **Conclusão:** equivalência material dos dois consumidores provada.

## 6. Tremorzilla Beam — `alexscaves:tremorzilla_beam`

- JSON e factory: §0.1 e §0.3, idênticos.
- Consumidor: `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class`.
  - 1.0.10 `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` → 1.1.3 `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` (DIFF).
  - `hurtEntitiesAround(Vec3,FFFZZZ)Z` — todas as âncoras seladas reaparecem nos **mesmos offsets**: flag de feixe testada em `@63-65`, `causeTremorzillaBeamDamage @76`, `DamageSources.mobAttack @82-87`, `EntitySelector.NO_CREATIVE_OR_SPECTATOR @101`, `getEntitiesOfClass @104`, `LivingEntity.is @139`, `isAlliedTo @148`, `distanceToSqr @193`, `canEntityBeHurtByBeam @213`, `KaijuMob @226`, `ACCompat.hurt @237`.
  - Pós-dano idêntico: `knockbackTarget @285`, `getHealth @295`, `Enemy @305`, `killCountFromBeam @313-318`, `IRRADIATED @327`, `MobEffectInstance @345` com `sipush 6000 @341` (duração) e `iconst_2 @344` (amplifier), `addEffect @348`.
  - Callsites de `hurtEntitiesAround`:
    - `tick()` — 7 sites (`@1455`, `@1537`, `@1558`, `@1579`, `@1599`, `@1619`, `@1863`), todos com flag de feixe `false` e dano `10.0F`.
    - `stompEffect(ZFFFF)` — 1 site (`@357`), flag de feixe `false`.
    - `tickBreath()` — **2 sites** (`@574`, `@600`), ambos com **flag de feixe `true`** e **`20.0F` na posição de dano** (`fload_3` consumida por `ACCompat.hurt`); `Level.clip` com `COLLIDER/NONE` em `@393`; gate `beamTime % 3` em `@420-421`; `breakBlocksAround` em `@547`/`@647`.
  - **Delta não semântico em `tickBreath`:** os offsets internos mudaram em relação ao selo (`hurtEntitiesAround` selado em `@552/@578`; 1.1.3 em `@574/@600`; `breakBlocksAround` selado `@525/@620`; 1.1.3 `@547/@647`). A ordem, o gate `% 3`, os dois operandos `20.0F`, as flags `true,true,false` e o helper permanecem; o deslocamento é compatível com recompilação/port e não cria nova raiz, novo dano ou novo tipo. O selo de 1.0.10 permanece histórico.
- **Conclusão:** o contrato de dano do feixe (factory, helper, 2 callsites, 20.0F, Irradiated 6000/2) está preservado em 1.1.3; a diferença de hash do consumidor não altera o tipo de dano.

## 7. Resumo dos deltas registrados

| Objeto | Delta 1.1.3 | Impacto no contrato |
|---|---|---|
| `dark-arrow` | `getDefaultPickupItem` → `new ItemStack(Items.ARROW)`; construtores passam `Items.ARROW`; novo `tryPickup` → `false` | Contrato de dano preservado; pickup continua desabilitado; ficha 1.0.10 desatualizada apenas no detalhe do item padrão |
| `tremorzilla-beam` | offsets internos de `tickBreath` deslocados (+22/+27), mesma ordem/constantes | Nenhum; helper e operandos de dano iguais |
| demais | somente constant-pool/reindexação | Nenhum; fluxo e constantes idênticos |

## 8. Limites

- `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `NO_MUTATION`/fail-closed.
- Equivalência material é estática (bytecode 1.1.3 vs selo 1.0.10); não mede dano efetivo, mitigação, críticos, atribuição de kill, PvP, cooldown ou persistência após reload.
- `20.0F`/`10.0F`/`4F` continuam **pedidos de dano** ao provider/engine, não HP efetivamente perdido.
- Os selos 1.0.10 das seis fichas permanecem intactos; este documento é complementar e não substitui os contratos históricos.

## 9. Reprodução

1.1.3, por classe (PowerShell, JAR original somente leitura):

```
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.DarkArrowEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.DesolateDaggerEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.DinosaurSpiritEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.ExtinctionSpearEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.item.GumballEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.entity.living.TremorzillaEntity
javap -classpath "<...>\alexscaves-1.1.3-neoforge+1.21.1.jar" -p -s -c com.github.alexmodguy.alexscaves.server.misc.ACDamageTypes
```

Comparação SHA-exata por path no [`EVIDENCE-MANIFEST-1.1.3.json`](EVIDENCE-MANIFEST-1.1.3.json); tags `minecraft` conferidas diretamente no ZIP (`zipfile` + `hashlib.sha256`). Âncoras de instrução comparadas em ordem contra os selos `damage-types/*.json` e `EXACT-*-1.0.10.json`.
