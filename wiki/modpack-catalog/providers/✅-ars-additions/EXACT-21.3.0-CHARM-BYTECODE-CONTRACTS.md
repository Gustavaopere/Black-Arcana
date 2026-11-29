# Ars Additions 21.3.0 — contratos técnicos estáticos dos 12 charms (artefato SHA-exato)

**Escopo:** 12 raízes semânticas independentes declaradas por `CharmRegistry$CharmType` no JAR físico `ars_additions-1.21.1-21.3.0.jar`. Nenhuma identidade adicional é criada por callbacks, sobrecargas de Curios, mixins, efeitos aplicados ou receitas: todos são produtores/consumidores das mesmas 12 raízes (`+0` neste lote). Os números adiante são **operandos literais lidos de bytecode** (`javap -p -c -s`, JDK 21) ou valores serializados nos JSONs do JAR; não são medições de gameplay.

**Estado das 12 fichas:** ✅ contrato técnico estático concluído; ⚠️ hook mutador `NOT_VERIFIED`, QA físico `NOT_TESTED`, homologação de perk `NOT_CERTIFIED`, universo integral do provider `false`. A aprovação estática não autoriza runtime, duplicação de custo ou efeito aceito em servidor.

## 1. Artefato e reprodutibilidade

| Campo | Valor observado |
|---|---|
| JAR | `ars_additions-1.21.1-21.3.0.jar` (MODS_PATH.txt) |
| Tamanho | `1458261` bytes |
| SHA-1 | `ce2440b606acb20b79a42bf7c6c24d163c93241f` |
| SHA-256 | `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b` |
| Host observado | `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd` |
| Versão/classe | Minecraft 1.21.1, NeoForge, Java 21; `CharmType` declara 12 constantes (`$values`, `bipush 12`) |

Comandos reproduzíveis (somente leitura; saídas em `scratch/`):

```powershell
Get-FileHash -Algorithm SHA1   '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar'
Get-FileHash -Algorithm SHA256 '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar'
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.setup.registry.CharmRegistry\$CharmType
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.common.item.curios.Charm
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.setup.registry.CharmRegistry
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.common.item.data.CharmData
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.common.recipe.imbuement.CharmChargingRecipe com.github.jarva.arsadditions.common.recipe.imbuement.CharmChargingRecipe\$Serializer
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -p -c -s com.github.jarva.arsadditions.server.util.PlayerInvUtil com.github.jarva.arsadditions.common.util.CooldownManager
javap -classpath '<MODS_PATH>\ars_additions-1.21.1-21.3.0.jar' -v com.github.jarva.arsadditions.common.item.curios.Charm
```

Os JSONs `data/ars_additions/recipes/apparatus/*_charm.json` e `data/ars_additions/recipes/imbuement_charging/*_charm.json` foram lidos diretamente do ZIP com `zipfile` do Python, sem extrair para a pasta do JAR. O arquivo `javap-com_github_jarva_arsadditions_server_util_CooldownManager.txt` falhou com `class not found`; a classe canônica de cooldown é `common/util/CooldownManager`, não `server/util`.

## 2. Identidade e parâmetros declarados (`CharmType`)

Construtor `(String,int,int,int,String,String,ItemLike...)`: nome enum, ordinal, **charges**, **costPerCharge**, nome exibido, descrição e pedestais (`offsets 74-104`). `getSerializedName()` = `name().toLowerCase(Locale.ENGLISH)` com concatenação `_charm` (`offsets 141-149`); os IDs de receita confirmam o sufixo. A tabela vem do inicializador estático (`offsets 206-511`); `desc` é texto da própria declaração, não interpretação.

| Enum / ID serializado | Nome exibido | charges | costPerCharge | Pedestais (em ordem) |
|---|---|---:|---:|---|
| `FIRE_RESISTANCE` / `fire_resistance_charm` | Emberward | 1000 | 5 | magma_cream, lava_bucket, flint_and_steel |
| `UNDYING` / `undying_charm` | Second Wind | 1 | 2000 | totem_of_undying, crying_obsidian, glowstone |
| `DISPEL_PROTECTION` / `dispel_protection_charm` | Unyielding Magic | 3 | 1000 | milk_bucket, shield, spider_eye, wither_rose |
| `FALL_PREVENTION` / `fall_prevention_charm` | Featherlight | 20 | 20 | feather, phantom_membrane |
| `WATER_BREATHING` / `water_breathing_charm` | Ocean's Breath | 1000 | 5 | pufferfish, ink_sac, kelp |
| `ENDER_MASK` / `ender_mask_charm` | Ender Serenity | 100 | 10 | pumpkin, chorus_fruit |
| `VOID_PROTECTION` / `void_protection_charm` | Void's Salvation | 1 | 2000 | ars_nouveau:stable_warp_scroll, end_stone_bricks |
| `SONIC_BOOM_PROTECTION` / `sonic_boom_protection_charm` | Resonant Shield | 3 | 1000 | sculk, shield, white_wool |
| `WITHER_PROTECTION` / `wither_protection_charm` | Decay's End | 10 | 100 | wither_rose, wither_skeleton_skull, milk_bucket |
| `GOLDEN` / `golden_charm` | Gilded Friendship | 1000 | 5 | golden_helmet, golden_chestplate, golden_leggings, golden_boots, gilded_blackstone |
| `NIGHT_VISION` / `night_vision_charm` | Darkvision | 20 | 10 | lantern, torch |
| `POWDERED_SNOW_WALK` / `powdered_snow_walk_charm` | Snowstride | 1000 | 5 | leather_boots, powder_snow_bucket |

Os 12 JSONs `apparatus` usam `minecraft:glass_bottle` como reagent, `keepNbtOfReagent=false` e **`sourceCost: 0`** explicitamente serializado. Não existe custo Source de criação a inventar.

## 3. Item, cargas e componente de dados

`Charm(int)` (`Charm.java`, offsets 6-26): `stacksTo(1)`, `durability(uses)`, componente `CHARM_DATA` inicializado com `new CharmData(uses)` e campo final `uses`. `getMaxDamage` devolve `uses` (84-89); `getDamage` = `uses - CharmData.getOrDefault(stack, uses).charges` (91-102); `isBarVisible` = `charges != uses` (104-120). `setDamage` é vazio (137-140); `isRepairable` e `isEnchantable` são `false` (142-152); `isDamageable` = `CharmRegistry.isEnabled(stack)` (154-159).

`CharmData` é um `record` com `int charges`. `use(int)` grava `charges - amount`; `set(int)` aplica `Math.max(valor, 0)`; `getOrDefault(stack)` usa default `0` e `getOrDefault(stack, uses)` usa default `uses`. A barra de durabilidade é, portanto, uma projeção do componente, não um desgaste independente.

**Autoridade de localização:** `CharmRegistry.getCharm` usa `PlayerInvUtil.findItem`, que procura, em ordem: mão principal, mão secundária, primeiro slot Curios encontrado e, para `Player`, cada slot do inventário normal (`offsets 50-98` da sobrecarga `LivingEntity`; `10-48` da sobrecarga `Player`). `isEnabled(type, entity)` exige apenas que esse stack não esteja vazio; `isEnabled(stack)` exige `charges > 0`. Um mesmo charm não deve gerar dois efeitos por estar em duas superfícies de inventário: a busca retorna o primeiro casado.

## 4. Computação comum de evento (`CharmRegistry`)

`processCharmEvent(entity, type, Supplier<Boolean>, BiFunction)` (`offsets 101-146`): (1) se o `Supplier` for falso, retorna falso sem efeito; (2) se não houver stack casado, retorna falso; (3) aplica a `BiFunction`, obtendo um `int` de custo; (4) se a entidade for `Player` em criativo, retorna verdadeiro **sem debitar cargas**; (5) se `custo > 0`, chama `useCharges`, que subtrai e grava via `CharmData.write`. O resultado booleano da aplicação do efeito (por exemplo `addEffect`) é descartado onde o bytecode usa `pop`: efeito *tentado* não é sinônimo de efeito *aceito* pelo motor.

`every(type, ticks, entity, cost)` (`offsets 148-169`): constrói `CharmCooldownKey(type, entity.getUUID())` e retorna `cost` somente se `CooldownManager.shouldRun(key, level.getGameTime(), ticks)`. `CooldownManager.shouldRun` é `common/util/CooldownManager` com `HashMap<T,Long>`; `server/util/CooldownManager` não existe neste JAR. Cooldowns são por tipo+UUID, não por stack.

## 5. Contrato causal por charm (handlers e lambdas)

Mapeamento `invokedynamic → lambda` conferido na tabela `BootstrapMethods` do `javap -v` (`offsets 2243+`). `handleDamage` (`Charm.java` 310-349) registra quatro tipos em sequência; `tick` (270-294) registra três; `handeUndying` (296-308), `denyMobEffects` (351-363) e `handeDispel` (365-395) são estáticos anotados com `@EventBusSubscriber(modid="ars_additions", bus=GAME)` na própria classe (runtime annotations, offsets 2236-2242 do `javap -v`).

| Charm | Gatilho e condição (offsets JVM) | Efeito aplicado e custo |
|---|---|---|
| Emberward / FIRE_RESISTANCE | `handleDamage` offset 4-21 → `$12` (564-572): `source.is(DamageTypeTags.IS_FIRE)` | `$13` (548-562): `setNewDamage(0.0f)` e `every(FIRE_RESISTANCE, 20, entity, (int) originalDamage)`. Custo **truncado** para `int` e limitado a uma vez por 20 ticks por entidade. |
| Ocean's Breath / WATER_BREATHING | `handleDamage` 23-42 → `$14` (538-546): `source.is(DamageTypeTags.IS_DROWNING)` | `$15` (526-536): `setNewDamage(0.0f)`, custo `(int) originalDamage`, **sem** chamada a `every` (sem throttle interno). |
| Void's Salvation / VOID_PROTECTION | `handleDamage` 46-68 → `$16` (516-524): `source.is(DamageTypes.FELL_OUT_OF_WORLD)` | `$18` (466-496): `setNewDamage(0.0f)`; se o level for `ServerLevel`, lê `LODESTONE_TRACKER.target()` e `$17` (498-514) chama `server.getLevel(dim)` + `TeleportUtil.teleport(level, pos, entity.getRotationVector(), entity)` + `resetFallDistance()`; custo `1`. Sem alvo de lodestone, o dano ainda é anulado e o custo `1` é debitado. |
| Void's Salvation — gravação de destino | `tick` 38-56 → `$8` (657-679): `entity.onGround()` **e** `blockPosition().below()` com `isRedstoneConductor(level,pos)` | `$9` (631-655): grava no stack `LODESTONE_TRACKER = new LodestoneTracker(Optional.of(GlobalPos.of(dimension, blockPosition)), false)`; custo `0`. É preparação de destino, não teleporte. |
| Resonant Shield / SONIC_BOOM_PROTECTION | `handleDamage` 69-91 → `$19` (456-464): `source.is(DamageTypes.SONIC_BOOM)` | `$20` (446-454): `setNewDamage(0.0f)`, custo `1`. |
| Second Wind / UNDYING | `handeUndying` → `$10` (622-629): entidade é `Player` | `$11` (574-620): `setHealth(1.0f)`, `removeAllEffects()`, `REGENERATION(900,1)`, `ABSORPTION(100,1)`, `FIRE_RESISTANCE(800,0)`, `broadcastEntityEvent((byte)35)`, `event.setCanceled(true)`; custo `1`. Durações em ticks do bytecode. |
| Decay's End / WITHER_PROTECTION | `denyMobEffects` → `$21` (435-444): `MobEffectEvent.Applicable.getEffectInstance().getEffect().equals(MobEffects.WITHER)` | `$22` (421-433): `setResult(DO_NOT_APPLY)` e `every(WITHER_PROTECTION, 20, entity, 1)`; custo `1` no máximo a cada 20 ticks. |
| Unyielding Magic / DISPEL_PROTECTION | `handeDispel`: `rayTraceResult instanceof EntityHitResult` e entidade é `LivingEntity` (5-38); `$23` (407-419): `!event.shooter.equals(target)` | `$24` (397-405): `setCanceled(true)`, custo `1`. Dispel do próprio atirador não é protegido. |
| Featherlight / FALL_PREVENTION | `tick` 0-18 → `$4` (742-754): `entity.fallDistance > 3.0f` | `$5` (727-740): `addEffect(new MobEffectInstance(SLOW_FALLING, 100))`, custo `1` por tick em que a condição ocorre (sem `every`). |
| Darkvision / NIGHT_VISION | `tick` 19-37 → `$6` (696-725): `brightness = level.getRawBrightness(pos, level.getSkyDarken())`; condição `brightness < 5 && (efeito NIGHT_VISION ausente OU duration <= 200)` | `$7` (681-694): `addEffect(new MobEffectInstance(NIGHT_VISION, 600))`, custo `1` por aplicação (sem `every`). |
| Snowstride / POWDERED_SNOW_WALK | `canWalkOnPowderedSnow(entity)` 235-243 → `$2` (767-772): `Supplier` constante `true` | `$3` (756-765): `every(POWDERED_SNOW_WALK, 20, entity, 1)`; custo `1` no máximo a cada 20 ticks. |
| Ender Serenity / ENDER_MASK | `isEnderMask(entity, enderman)` 180-191 → `$0` (785-838): `viewVector.normalize()` · `toEnderman.normalize()` com `dot > 1.0 - 0.025/length` **e** `entity.hasLineOfSight(enderman)` | `$1` (774-783): `every(ENDER_MASK, 20, entity, 1)`; custo `1` no máximo a cada 20 ticks. |
| Gilded Friendship / GOLDEN | `makesPiglinsNeutral(entity)` 210-216: apenas `isEnabled(GOLDEN, entity)` | Sem custo nesse callback. `PiglinAiMixin.angerNearbyPiglins` cancela o evento quando a condição `$0` (flag e lista não vazia) é verdadeira, custo `1` sem throttle; `PiglinBruteAiMixin.modifyTarget` filtra alvo com GOLDEN ativo (`processCharmEvent`), custo `10` via `every(GOLDEN, 20, entity, 10)` (offsets 33-42). |

`inventoryTick` (245-258) e `curioTick` (260-268) apenas convergem para `tick(stack, LivingEntity)`; não criam segunda identidade. `WixieCharmMixin.useOnBlock` substitui apparatus por `EnchantingWixieCauldron` em `ServerPlayer` — wiring de sistema alheio aos efeitos dos charms, fora da cadeia causal deste lote.

## 6. Recarga, custo Source e distinção de campos

`CharmChargingProvider.addEntries()` passa `type.getCostPerCharge()` para `CharmChargingRecipe`. No entanto, o codec do serializer usa a chave **`costPerDamage`** com `optionalFieldOf("costPerDamage", 10)` (`Serializer` offsets 42-52). Record e Getter usam `costPerCharge` internamente; os nomes não devem ser tratados como grandezas diferentes. `getSourceCost` = `stack.getDamageValue() * costPerCharge` (`recipe` offsets 73-84); `matches` exige item `Charm` com `getDamage(stack) != 0`; `assemble` copia o stack e chama `setCharges(copy, copy.getMaxDamage())` (57-71). `canCraftInDimensions` = `false` e `getResultItem` = `ItemStack.EMPTY` (86-96) — o resultado vem do fluxo do Imbuement Chamber, não de craft de grade.

JSONs serializados: `costPerDamage` explícito para 10 charms; `ender_mask_charm` e `night_vision_charm` omitem o campo e caem no default `10`, que coincide com `costPerCharge` do enum. Custo de recarga completa a partir de zero = `charges × costPerCharge`: 5000 (Emberward, Ocean's Breath, Gilded Friendship, Snowstride), 2000 (Second Wind, Void's Salvation), 3000 (Unyielding Magic, Resonant Shield), 400 (Featherlight), 1000 (Ender Serenity, Decay's End), 200 (Darkvision). Esses valores são **defaults serializados/default de codec**, não medição do saldo efetivo do jogador.

## 7. Fronteira de interoperabilidade e validação

- Autoridade: estado de carga, interceptação de evento, cancelamento, cooldown, teleporte e custo Source pertencem a Ars Additions/Ars Nouveau. Black Arcana não deve manter espelho de cargas, reaplicar dano/efeito cancelado, cobrar Source em dobro ou tratar o `setDamage` vazio como reparo.
- `addEffect` e `setBlockAndUpdate` têm retorno booleano descartado (`pop`); o bytecode prova a **tentativa**, não a aceitação em servidor. `TeleportUtil.teleport` é a fronteira funcional do teleporte; validação de destino/loaded chunk/protection não foi auditada aqui (`NÃO VERIFICADO`).
- Nenhuma API mutadora, adapter RPG, hook homologado, config efetiva do pack, QA físico, multiplayer ou universo integral do provider foi verificado. `mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `perk_certification = NOT_CERTIFIED`; `runtime_dispatch = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed); `provider_universe_closed = false`.
- Segunda leitura própria: cada operando das tabelas foi reconferido contra o disassembly listado na seção 1; nenhuma ficha promove "potencial de perk" a hook confirmado.

Fichas: [`charms/INDEX.md`](charms/INDEX.md). Manifesto: [`../meta/PERK-READY-CERTIFICATIONS.json`](../../meta/PERK-READY-CERTIFICATIONS.json).
