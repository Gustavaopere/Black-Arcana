# Astrape — Lightning Spear (lançamento carregado)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33` (NeoForge, Minecraft 1.21.1, mod id `cataclysm`)
- **Artefato pinned no ledger**: SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, SHA-256 `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`, 73375667 bytes
- **Nota de divergência**: JAR físico instalado é reempacote do 3.33 (SHA-1 `f0310277…`); classes pertinentes byte-idênticas ao pinned (ver `ancient-spear.md`).
- **Raiz semântica (provider)**: `2/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:astrape` (`ModItems.ASTRAPE`, id `"astrape"`)
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Astrape` (`extends Cataclysm_Weapon`)
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: uso carregado — `Astrape.use` chama `player.startUsingItem(hand)` e retorna `InteractionResultHolder.consume(stack)`; o disparo ocorre em `Astrape.releaseUsing(ItemStack, Level, LivingEntity, int)`.
- **Condição de disparo**: `i = getUseDuration(stack, livingEntity) - timeLeft`; `f = getPowerForTime(i)`; só dispara se `f >= 0.5` (`dcmpg 0.5; iflt return`).
- **Animação/duração**: `UseAnim.SPEAR`; `getUseDuration = 72000` ticks.

## 3. Condições
- Requer `LivingEntity instanceof Player` (senão return).
- Som `ModSounds.EMP_ACTIVATED` (PLAYERS, vol 1.0, pitch 0.8) toca antes da guarda de lado; spawn/cooldown executam apenas no servidor (`level.isClientSide` → return).
- Cooldown aplicado somente se `level.addFreshEntity(lightning)` retornar `true`: `player.getCooldowns().addCooldown(this, CMCommonConfig$Astrape.cooldown)`.

## 4. Efeitos
- Instancia `Lightning_Spear_Entity(player, vec3.normalize(), level, (float)CMCommonConfig$Astrape.damage, 2.5d)`; seta yaw/pitch a partir do look vector (`atan2` + 57.29577951308232d), posiciona em `(lightning.getX(), player.getY(0.75d), lightning.getZ())`, configura `setAreaDamage((float)CMCommonConfig$Astrape.areaDamage)` e `setAreaRadius(1.0f)`, e spawna.
- No impacto: `Lightning_Spear_Entity` causa dano por `CMDamageTypes.causeLightningDamage` (ou magic 5.0 sem owner LivingEntity) em hit de entidade; em hit de bloco spawna `Lightning_Area_Effect_Entity` + `Lightning_Storm_Entity` e se descarta (ver `astrape.md` para cadeia causal detalhada).

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor / origem |
|---|---:|
| Gate de carga | `getPowerForTime(i) >= 0.5`; `f=i/20; f=(f*f+2*f)/3; clamp 1.0` |
| Dano do projétil | `CMCommonConfig$Astrape.damage` (default 11.0) |
| Dano de área | `CMCommonConfig$Astrape.areaDamage` (default 2.0) |
| Raio de área | `1.0f` (fixo no item) |
| Cooldown | `CMCommonConfig$Astrape.cooldown` (default 60) |
| Atributos (registro) | dano 9.5, vel -2.6, ENTITY_INTERACTION_RANGE +2.0 ADD_VALUE |
| Atributos (patch) | merge com `-1.0+attackDamage` (def 10.5), `-4.0+attackSpeed` (def 1.4) |

## 6. Produtores / Consumidores
- **Produtor**: `Astrape.releaseUsing` / `Astrape.use`.
- **Consumidor**: `Lightning_Spear_Entity` (projétil) → `Lightning_Area_Effect_Entity` / `Lightning_Storm_Entity` em hit de bloco; `CMDamageTypes.causeLightningDamage`.
- **Config**: `CMCommonConfig$Astrape` (damage/areaDamage/cooldown/attackDamage/attackSpeed).

## 7. Autoria / Estado
- **Classes-fonte**: `Astrape.java`, `Lightning_Spear_Entity.java`, `Lightning_Area_Effect_Entity.java`, `Lightning_Storm_Entity.java`.
- **Evidência**: `scratch/cat-analyses/astrape-full.txt`; corpus `all-classes.txt` (Lightning_Spear_Entity 46586+, LAEE 26396+, LSE 27089+); config 14647+; ModItems 69735/72483.
- **Estado**: nível 2 certificado. Sem hook mutador / QA física.

## 8. Interoperabilidade / Boundary
- **Superfície observável**: item `cataclysm:astrape`, entidade `cataclysm:lightning_spear`, efeitos de área/raio no impacto, som `emp_activated`, cooldown.
- **Contrato mutador**: nenhum (NO_MUTATION / fail-closed).

---
**Comandos reproduzíveis**: `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.items.Astrape` (`scratch/cat-analyses/astrape-full.txt`); seções corpus para `Lightning_Spear_Entity`/`Lightning_Area_Effect_Entity`/`Lightning_Storm_Entity` em `scratch/cat-analyses-extra/all-classes.txt`.
**Data da certificação**: 2026-12-16.
