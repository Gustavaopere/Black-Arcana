# Astrape — Lightning Spear (item raiz / contrato de uso)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33` (NeoForge, Minecraft 1.21.1, mod id `cataclysm`)
- **Artefato pinned no ledger**: SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, SHA-256 `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`, 73375667 bytes
- **Nota de divergência**: o JAR físico instalado (`L_Ender's Cataclysm 1.21.1-3.33.jar`, SHA-1 `f0310277…`) é um reempacote do 3.33; classes pertinentes verificadas por javap/byte-identidade (ver ancient-spear.md para método). Claims estáticos valem para o artefato pinned.
- **Raiz semântica (provider)**: `2/27` — ação de equipamento supervisionada pelo provider (mesma raiz de `astrape-lightning-spear.md`)
- **Owner canônico**: `cataclysm:astrape` (registro `ModItems` `lambda$static$159`: string `"astrape"` → `DeferredItem ASTRAPE`)
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Astrape` (`extends com.github.L_Ender.cataclysm.items.Cataclysm_Weapon`; `SourceFile: Astrape.java`)
- **Entidade projetada**: `com.github.L_Ender.cataclysm.entity.projectile.Lightning_Spear_Entity` (`extends Elemental_Spear_Entity`; registrado como `ModEntities.LIGHTNING_SPEAR`, id `"lightning_spear"`, corpus linha 66929 / Decl 64216 região)
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `use(Level, Player, InteractionHand)` → `player.startUsingItem(hand)` e retorna `InteractionResultHolder.consume(stack)` (Astrape bytecode 600–614). O lançamento ocorre em `releaseUsing`.
- **`releaseUsing`** (`public void releaseUsing(ItemStack, Level, LivingEntity, int)`, Astrape 381–555): (1) `if (!(livingEntity instanceof Player)) return` (0–4); (2) `i = getUseDuration(stack, livingEntity) - timeLeft` (13–22); (3) `f = getPowerForTime(i)` (24–29); (4) se `f < 0.5d` retorna (31–38, `iflt 286`); (5) toca som `ModSounds.EMP_ACTIVATED` em `PLAYERS`, vol 1.0f, pitch 0.8f, na posição do player (41–76) — **antes** da guarda de lado; (6) `if (level.isClientSide) return` (79–83); (7) calcula direção/yaw/pitch, instancia `Lightning_Spear_Entity`, configura e spawna; (8) se `addFreshEntity` retornou true, aplica cooldown (269–283).
- **Animação de uso**: `UseAnim.SPEAR` (`getUseAnimation` retorna `SPEAR`, 352–364).
- **Duração máxima de uso**: `72000` ticks (`getUseDuration` retorna 72000, 366–379).
- **Ações de item**: `canPerformAction` retorna `ItemAbilities.DEFAULT_TRIDENT_ACTIONS.contains(ability)` (628–636).
- **Ataque a bloco**: `canAttackBlock` retorna `!player.isCreative()` (326–346).
- **Tooltip**: adiciona `item.cataclysm.astrape.desc` com estilo `DARK_GREEN` (`appendHoverText`, 645–657).

## 3. Condições
- **Lado**: o som `EMP_ACTIVATED` toca antes da guarda (executa em ambos os lados); spawn/cooldown só no servidor (`level.isClientSide` → return, 79–83).
- **Entidade**: apenas `Player` (instanceof guard, 0–4).
- **Carga mínima**: `getPowerForTime(i) >= 0.5` onde `i = getUseDuration - timeLeft`; `getPowerForTime` (557–584): `f = i/20f; f = (f*f + 2f*f)/3f; if (f > 1f) f = 1f; return f` (equivalente a `min(1, ((p/20)^2 + 2*(p/20))/3)`), atingindo 0.5 em ~11.6 ticks (gate prático ≈ ≥12 ticks de hold).
- **Cooldown**: aplicado após spawn bem-sucedido via `player.getCooldowns().addCooldown(this, CMCommonConfig$Astrape.cooldown)` (274–283); default 60 (config estática).

## 4. Efeitos
### 4.1 Lançamento de `Lightning_Spear_Entity`
- **Direção**: `look = player.getLookAngle()`; `vec3 = new Vec3(look.x, look.y, look.z).normalize()` (86–118).
- **Yaw**: `(float)(Mth.atan2(vec3.z, vec3.x) * 57.29577951308232d + 90.0f)` (120–141).
- **Pitch**: `-(float)(Mth.atan2(vec3.y, sqrt(vec3.x*vec3.x + vec3.z*vec3.z)) * 57.29577951308232d)` (143–183).
- **Construção**: `new Lightning_Spear_Entity(player, vec3.normalize(), level, (float)CMCommonConfig$Astrape.damage, 2.5d)` (185–204, ctor `(LivingEntity;Vec3;Level;FD)V`); o 5º arg (`double 2.5d`) é passado ao ctor da entidade (não é `areaDamage`).
- **Setup**: `setYRot(yRot)`, `setXRot(xRot)` (209–220); `setPos(lightning.getX(), player.getY(0.75d), lightning.getZ())` (223–243); `setAreaDamage((float)CMCommonConfig$Astrape.areaDamage)` (246–252); `setAreaRadius(1.0f)` (255–258).
- **Spawn**: `level.addFreshEntity(lightning)` (261–264). Cooldown só se `flag == true`.

### 4.2 Contrato da entidade `Lightning_Spear_Entity` (cadeia causal delimitada)
- **Classe**: `Lightning_Spear_Entity extends Elemental_Spear_Entity` (accelerationPower 0.1d no ctor base). Campos: `HPdamage`, `Area_Radius`, `Area_Damage` (floats), + herdados (`damage`, `STATE`).
- **`onHitEntity`** (servidor, `ServerLevel`): se owner é `LivingEntity` e alvo não é aliado/mesmo/owner-aliado → dano = `target.hurt(CMDamageTypes.causeLightningDamage(this, ownerLiving), this.getDamage())`; se hurt e alvo vivo → `EnchantmentHelper.doPostAttackEffects(serverLevel, target, damageSource)`. Se owner não é `LivingEntity` → `target.hurt(damageSources().magic(), 5.0f)`.
- **`onHitBlock`** (servidor, `!isClientSide`): cria `Lightning_Area_Effect_Entity` na posição do hit (`BlockHitResult.getLocation()`), configura `setRadius(getAreaRadius())`, `setOwner(owner as LivingEntity)`, `setRadiusOnUse(-1.0f)`, `setDamage(getAreaDamage())`, `setWaitTime(12)`, `setDuration(getDuration()/2)`, `setRadiusPerTick(-getRadius()/getDuration())`, adiciona ao nível; cria `Lightning_Storm_Entity(level, x,y,z, yRot, -5 delay, getAreaDamage(), getHpDamage(), owner, 2.0f size)`, adiciona ao nível; chama `discard()`.
- **Persistência**: `addAdditionalSaveData/readAdditionalSaveData` salvam `area_damage`, `hp_damage`, `area_radius` (float).
- **`getInertia`**: `0.95f`.

### 4.3 Efeitos de área (consumidores diretos)
- **`Lightning_Area_Effect_Entity`**: entidade de área (radius/damage/waiting synched). No servidor, após `waitTime`, a cada 5 ticks causa dano em `LivingEntity` dentro da AABB: se sem owner usa `damageSources().lightningBolt()`; com owner usa `CMDamageTypes.causeLightningDamage(this, owner)` com `getDamage()`; respeita invulnerabilidade/aliança/owner. Radius decai por `radiusPerTick` (descarta se < 0.5). Duração = `waitTime + duration`.
- **`Lightning_Storm_Entity`**: efeito visual/raio atrasado (`delay`, default -5 no spawn). No servidor, nos ticks `life==delay+11..+14` aplica `damageEntityLivingBaseNearby(0.1d)` (AABB inflada 0.1); descarte após `life > delay+20`. Dano por alvo: se sem caster `magic()` com `getDamage()`; com caster `causeLightningDamage(this, caster)` com `getDamage() + getMaxHealth()*getHpDamage()` (dano flat + % da vida máxima), respeitando alianças/invulnerabilidade. Cliente: partículas/sons cosméticos (`EMP_ACTIVATED` local no strike).

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor / origem | Evidência |
|---|---:|---|
| Duração máxima de uso | 72000 ticks | `Astrape.getUseDuration` ldc 72000 (366–379) |
| Animação | `UseAnim.SPEAR` | `getUseAnimation` (352–364) |
| Gate de carga | `getPowerForTime(i) < 0.5` → return | `releaseUsing` 24–38 |
| Fórmula de carga | `f=i/20; f=(f*f+2*f)/3; clamp 1.0` | `getPowerForTime` (557–584) |
| Som de ativação | `EMP_ACTIVATED`, PLAYERS, vol 1.0, pitch 0.8 | `releaseUsing` 41–76 |
| Dano base do projétil | `(float)CMCommonConfig$Astrape.damage` (default 11.0) | releaseUsing 197–200; config 14647+ |
| Arg. ctor extra | `2.5d` (5º arg do ctor Lightning_Spear_Entity) | releaseUsing 201, ldc2_w 2.5d |
| Dano de área | `(float)CMCommonConfig$Astrape.areaDamage` (default 2.0) | releaseUsing 246–252; config |
| Raio de área | `1.0f` fixo | releaseUsing 255–258 (`fconst_1`) |
| Offset vertical spawn | `player.getY(0.75d)` | releaseUsing 232–235 |
| Cooldown | `CMCommonConfig$Astrape.cooldown` (default 60) | releaseUsing 280–283; config |
| Atributos (registro) | `createAttributes(9.5f, -2.6f, [ENTITY_INTERACTION_RANGE +2.0 ADD_VALUE])` | `ModItems.lambda$static$159` (72483) |
| Atributos (patch) | `mergeAttributes(-1.0f + CMCommonConfig$Astrape.attackDamage, -4.0f + CMCommonConfig$Astrape.attackSpeed, ∅)` | `ModItems.lambda$modifyComponents$305` (~69735) |
| Defaults config (atributos) | attackDamage 10.5, attackSpeed 1.4 | `CMCommonConfig$Astrape` clinit (corpus 14647+) |

## 6. Produtores / Consumidores
- **Produtor**: `Astrape.releaseUsing` (uso carregado) / `Astrape.use` (inicia carregamento).
- **Som**: `ModSounds.EMP_ACTIVATED` (`emp_activated`, registry 78237/79774/80501).
- **Entidade projetada**: `Lightning_Spear_Entity` (spawnada via `Level.addFreshEntity`).
- **Consumidores de impacto**: `Lightning_Spear_Entity.onHitEntity` (dano direto + enchant post-attack) e `onHitBlock` (spawna `Lightning_Area_Effect_Entity` + `Lightning_Storm_Entity`, descarta projétil).
- **Dano**: `CMDamageTypes.causeLightningDamage`; fallback magic/lightningBolt conforme owner.
- **Cooldown**: `Player.getCooldowns().addCooldown`.
- **Config**: `CMCommonConfig$Astrape.{damage,areaDamage,cooldown,attackDamage,attackSpeed}`.

## 7. Autoria / Estado
- **Classes-fonte (JAR)**: `Astrape.java`, `Lightning_Spear_Entity.java`, `Elemental_Spear_Entity.java`, `Lightning_Area_Effect_Entity.java`, `Lightning_Storm_Entity.java`, `CMCommonConfig.java`, `ModItems.java`, `ModEntities.java`, `ModSounds.java`.
- **Evidência SHA-exata**: artefato pinned SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (ledger). Divergência do JAR físico é de container (reempacote 3.33).
- **Estado**: contrato estático nível 2 certificado. Sem hook mutador homologado, sem QA física (`NO_MUTATION`/fail-closed).

## 8. Interoperabilidade / Boundary
- **Superfície observável**: item `cataclysm:astrape`; spawn de `cataclysm:lightning_spear` (`Lightning_Spear_Entity`); em hit de bloco spawn de `Lightning_Area_Effect_Entity` + `Lightning_Storm_Entity`; som `cataclysm:emp_activated`; cooldown vanilla no item; atributos `ATTACK_DAMAGE/ATTACK_SPEED/ENTITY_INTERACTION_RANGE`.
- **Contrato mutador**: **nenhum** exposto/homologado. Reação futura só por observação (spawn de entidade, cooldown, som) — não por injeção.
- **Limites**: não foi feita engenharia de integração nem QA de runtime. `Lightning_Area_Effect_Entity`/`Lightning_Storm_Entity` têm comportamento próprio detalhado acima até a fronteira de dano/partículas; não foi necessário abrir toda a hierarquia de partículas/cliente.

---
**Comandos reproduzíveis (artefato pinned/JAR 3.33):**
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.items.Astrape` → `scratch/cat-analyses/astrape-full.txt`
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.entity.projectile.Lightning_Spear_Entity` (seção corpus `all-classes.txt`, linhas 46586+)
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.entity.projectile.Elemental_Spear_Entity` (corpus 40893+)
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.entity.effect.Lightning_Area_Effect_Entity` (corpus 26396+)
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.entity.effect.Lightning_Storm_Entity` (corpus 27089+)
- Config/registro: corpus linhas 14647+ (`CMCommonConfig$Astrape`), 66929 (`lightning_spear` id), 69735 (`modifyComponents$305`), 72483 (`static$159` Astrape), 79774/80501 (`emp_activated`).

**Data da certificação**: 2026-12-16.
