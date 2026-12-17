# Ancient Spear — Sandstorm Launch (charge-gated)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33` (NeoForge, Minecraft 1.21.1, mod id `cataclysm`)
- **Artefato pinned no ledger**: SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, SHA-256 `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`, 73375667 bytes
- **Nota de divergência**: o JAR físico instalado (`L_Ender's Cataclysm 1.21.1-3.33.jar`, SHA-1 `f0310277…`) é um reempacote do 3.33; as 15 classes `.class` pertinentes a esta ficha são byte-idênticas ao artefato pinned (12 item + 3 blockentity; verificação javap: 7/7 EXACT-MATCH). Os claims estáticos valem para o artefato pinned.
- **Raiz semântica**: `1/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:ancient_spear` (registro `ModItems` com a string `"ancient_spear"` → `DeferredItem ANCIENT_SPEAR`, `ModItems.lambda$static$171`)
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ancient_Spear` (`extends com.github.L_Ender.cataclysm.items.Cataclysm_Weapon`, `implements com.github.L_Ender.cataclysm.items.ILeftClick`)
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho primário**: `ILeftClick.onLeftClick` despachado por `ServerEventHandler.onPlayerInteract2` — evento NeoForge `PlayerInteractEvent.LeftClickEmpty` (clique esquerdo no vazio, sem bloco/entidade alvo). O handler (bytecode, offsets):
  - `flag := 0` (offsets 4–14, redundante nos dois ramos);
  - `offhand := player.getOffhandItem()` (19–22), `mainHand := player.getMainHandItem()` (27–30);
  - guarda de estase: `player.hasEffect(ModEffect.EFFECTSTUN)` → `return` antecipado (35–41, goto 135) — sob stase, nenhum dispatch e nenhum pacote;
  - se `offhand.getItem() instanceof ILeftClick` → `((ILeftClick) offhand.getItem()).onLeftClick(offhand, player)` (54–66; retorno booleano é descartado via `pop`), `flag = 1` (72–73);
  - se `mainHand.getItem() instanceof ILeftClick` → `((ILeftClick) mainHand.getItem()).onLeftClick(mainHand, player)` (84–96; retorno descartado), `flag = 1` (102–103);
  - **ambas as mãos** são verificadas; o 2º argumento de `onLeftClick` é o **player** (não um alvo);
  - se `event.getLevel().isClientSide && flag` → `PacketDistributor.sendToServer(new MessageSwingArm(InteractionHand.MAIN_HAND))` (104–132, classe `com.github.L_Ender.cataclysm.message.MessageSwingArm` — sincronização de swing client→server);
  - o handler **não** cancela o evento (`setCanceled` ausente neste método).
- **Contexto correlato**: `ServerEventHandler.onPlayerAttack` (`AttackEntityEvent`, offsets 0–36) **não** despacha `ILeftClick` — apenas `setCanceled(true)` quando o player tem `ModEffect.EFFECTSTUN` (13–15) ou `ModEffect.EFFECTGHOST_FORM` (31–33). Ou seja, sob estase/ghost-form o ataque inteiro é cancelado; fora disso, o callback vanilla `Item#hurtEnemy` segue o fluxo normal.
- **Gatilho secundário**: callback vanilla `Item#hurtEnemy` (corpo-a-corpo contra `LivingEntity`) → `Ancient_Spear.hurtEnemy`.
- **Condição de carga**: `isCharged(Player, ItemStack)` = `player.getAttackStrengthScale(0.5f) > 0.9f` (escala de carga de ataque > 90% na janela de carga completa de 0.5 s; o parâmetro `stack` não é usado no teste — evidência: `LineNumberTable` linha 32, bytecode offsets 0–17).
- **`onLeftClick`**: executa `launchTornado(stack, playerIn)` somente se `stack.is(ModItems.ANCIENT_SPEAR.get()) && (!playerIn instanceof Player || isCharged((Player) playerIn, stack))`; caso contrário retorna `false`.
- **`hurtEnemy`**: se `attacker instanceof Player && isCharged(player, stack)` → `launchTornado(stack, attacker)` (resultado descartado); **sempre** retorna `true`.
- **Ausências comprovadas**: não existe `releaseUsing` nesta classe; não há uso do botão direito com duração de uso nem tag NBT de cooldown neste contrato.

## 3. Condições
- **Lado servidor**: `launchTornado` retorna `false` imediatamente quando `entity.level().isClientSide` (bytecode offset 5–9); spawn e desgaste ocorrem apenas no servidor.
- **Estase**: sob `ModEffect.EFFECTSTUN`, o dispatch de clique-esquerdo é suprimido (guarda no `onPlayerInteract2`).
- **Durabilidade**: cada `launchTornado` bem-sucedido aplica `stack.hurtAndBreak(1, attacker, EquipmentSlot.MAINHAND)` (offsets 12–18); o callback vanilla `postHurtEnemy` aplica `stack.hurtAndBreak(1, attacker, MAINHAND)`.
- **Reparo**: `isValidRepairItem` aceita apenas `ModItems.ANCIENT_METAL_INGOT.get()` (item `cataclysm:ancient_metal_ingot`).
- **Duração do item**: 1800 (registro `ModItems.lambda$static$171`, `Item$Properties.durability(1800)`).

## 4. Efeitos
### 4.1 Lançamento de `Sandstorm_Projectile` (`launchTornado`)
- **Entidade**: `com.github.L_Ender.cataclysm.entity.projectile.Sandstorm_Projectile` (registrada como `cataclysm:sandstorm_projectile` em `ModEntities.SANDSTORM_PROJECTILE`; construtor de 4 args `(Level, LivingEntity, Vec3, float)`).
- **Direção de voo**: `dir = Vec3(-sin(yaw), -sin(pitch), cos(yaw)·cos(pitch))` (graus→radianos com `0.017453292f`), normalizada; yaw/pitch do `LivingEntity` atacante (`getYRot`/`getXRot`).
- **Posição de spawn**: `theta = yaw(rad) + π/2`; `(attacker.getX() + cos(theta), attacker.getEyeY() − 0.5, attacker.getZ() + sin(theta))` via `setPosRaw` (offset de 1,0 bloco perpendicular à direção do atacante).
- **Sequência**: `new Sandstorm_Projectile(level, attacker, dir.normalize(), (float) CMCommonConfig$AncientSpear.sandstormdamage)` → `projectile.setState(1)` → `setPosRaw(…)` → `level.addFreshEntity(projectile)` → retorna `true`.
- **`Sandstorm_Projectile`**: `lifeTicks = 290` no construtor; `STATE` (int) é um flag de spawn/despawn de animação — valor 0 = fase inicial (tick decrementa `lifeTicks`; remoção ao chegar a 0), valor 1 = estado lançado (`setState(1)`). Não há "estado void" ou similar no contrato.

### 4.2 Ausências documentadas (contrato 3.33)
- Sem som emitido pela classe do item; sem componente de dados (`DataComponent`) gravado no stack; sem mutação NBT; sem entidade "void" de lança. (Evidência de ausência: seções 7–8 desta ficha.)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor default | Origem / mecanismo |
|---|---|---|
| Dano de ataque efetivo | `9.5` | ver fórmula abaixo (`CMCommonConfig$AncientSpear.attackDamage` default 9.5) |
| Velocidade de ataque efetiva | `1.4` | ver fórmula abaixo (`CMCommonConfig$AncientSpear.attackSpeed` default 1.4) |
| Dano do projétil de vendaval | `6.0` | `CMCommonConfig$AncientSpear.sandstormdamage` (default 6.0; `d2f` no construtor do projétil, offsets 164–167) |
| Duração do projétil | `290` ticks | `Sandstorm_Projectile.lifeTicks` (construtor) |
| Duração do item | `1800` | `Item$Properties.durability(1800)` no registro |
| Raridade / stack / fogo | EPIC / 1 / fireResistant | `ModItems.lambda$static$171` |
| Alcance de interação | `+2.0` (ADD_VALUE, MAINHAND) | `AttributeContainer(Attributes.ENTITY_INTERACTION_RANGE, 2.0d, ADD_VALUE)` no registro |
| Carga mínima para disparo | `> 0.9` de `getAttackStrengthScale(0.5f)` | `Ancient_Spear.isCharged` |
| Valor de encantamento | `16` | `getEnchantmentValue` (`bipush 16`); `isEnchantable` = `true` |
| Quebra de bloco | cobweb `15.0`, `SWORD_EFFICIENT` `1.5`, demais `1.0` | `getDestroySpeed` |
| Ações de item | `ItemAbilities.DEFAULT_TRIDENT_ACTIONS.contains(ability)` | `canPerformAction` |
| Ataque a bloco | `!player.isCreative()` | `canAttackBlock` |
| Tooltip | `item.cataclysm.ancient_spear.desc` (DARK GREEN), após `Cataclysm_Weapon.appendHoverText` | `appendHoverText` |

### Fórmula dos atributos (registro + patch de componentes)
1. **Registro** (`ModItems.lambda$static$171`): `Cataclysm_Weapon.createAttributes(8.5f, −2.6f, [interactRange +2.0])` → entradas `ItemAttributeModifiers`: `ATTACK_DAMAGE +8.5` (grupo MAINHAND, op. ADD_VALUE, id `BASE_ATTACK_DAMAGE_ID`), `ATTACK_SPEED −2.6` (grupo MAINHAND, op. ADD_VALUE, id `BASE_ATTACK_SPEED_ID`), `ENTITY_INTERACTION_RANGE +2.0`.
2. **Patch** (`ModifyDefaultComponentsEvent`, handler `lambda$modifyComponents$311`): `AttributeUtils.mergeAttributes` adiciona `createAttributes(−1.0 + (float)cfg.attackDamage, −4.0 + (float)cfg.attackSpeed, ∅)`; `mergeAttributes` substitui entrada com mesmo (atributo, slot-group) e preserva as demais — com defaults, o resultado efetivo é `ATTACK_DAMAGE +8.5` e `ATTACK_SPEED −2.6`.
3. **Estatística do jogador** (bases vanilla: dano 1.0, velocidade 4.0): dano de ataque efetivo = `1.0 + (−1.0 + attackDamage)` = `attackDamage` (default 9.5); velocidade de ataque efetiva = `4.0 + (−4.0 + attackSpeed)` = `attackSpeed` (default 1.4).

### Configuração
- `CMCommonConfig$AncientSpear` (blocos estáticos, defaults): `attackDamage = 9.5d`, `attackSpeed = 1.4d`, `sandstormdamage = 6.0d`.
- Em runtime, `CMCommonConfig.Commonbake(CommonConfig)` sobrescreve esses estáticos com o spec TOML `CommonConfig$AncientSpear` (`TOOLS_AND_ABILITIES.*`: `SandstormDamage` + `toolConfig`). O patch de componentes lê os estáticos no momento do evento, portanto **config-overridable**.

## 6. Produtores / Consumidores
- **Produtor do evento**: `PlayerInteractEvent.LeftClickEmpty` (NeoForge) via `ServerEventHandler.onPlayerInteract2` (dispatch de off-hand + main-hand); callback vanilla `Item#hurtEnemy`/`Item#postHurtEnemy`.
- **Pacote de rede**: `com.github.L_Ender.cataclysm.message.MessageSwingArm` (client→server, `PacketDistributor.sendToServer`, offset 104–132 do `onPlayerInteract2`) — swing sync condicional (`level.isClientSide && dispatch-ocorrido`).
- **Consumidor de estado**: `Sandstorm_Projectile` (spawn em `Level.addFreshEntity`); `ItemStack.hurtAndBreak` (durabilidade); `ModItems.ANCIENT_METAL_INGOT` (reparo via anvil/crafting vanilla).
- **Fonte de parâmetros**: estáticos de `CMCommonConfig$AncientSpear` (defaults + bake do TOML).
- **Ausências**: sem mensagem de rede própria, sem `DataComponent` criado, sem efeito de status aplicado por esta classe.

## 7. Autoria / Estado
- **Código-fonte**: `Ancient_Spear.java`, `Cataclysm_Weapon.java`, `ServerEventHandler.java`, `AttributeUtils.java` compilados no JAR 3.33; mod L_Ender's Cataclysm, versão 3.33.
- **Evidência SHA-exata**: artefato pinned SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`; JAR físico é reempacote 3.33 (divergência apenas de container — classes byte-idênticas; ver nota na seção 1).
- **Estado**: contrato estático nível 2 certificado. QA física / homologação de hook: **não** (fail-closed, `NO_MUTATION`).

## 8. Interoperabilidade / Boundary
- **Surface observável**: spawn da entidade `cataclysm:sandstorm_projectile` (`Sandstorm_Projectile`); valores de atributo do item via componente `ItemAttributeModifiers`; item registrado `cataclysm:ancient_spear`; payload `MessageSwingArm` na rede (apenas cliente, condicional).
- **Contrato mutador**: **nenhum** exposto pelo provider nesta classe. Reação futura a este contrato far-se-ia por observação do spawn do projétil ou do evento `LeftClickEmpty`; nenhum hook oficial mutador é homologado por esta ficha.
- **Evidência de ausência dos claims "void impale" / `releaseUsing` / `Player_Ancient_Spear_Entity` / `THROWN_ANCHOR` / `HEAVY_SMASH` / `UseAnim.SPEAR` / cooldown NBT**:
  - (a) Dump javap completo da classe `Ancient_Spear` (`scratch/cat-analyses/ancient-spear-full.txt`, 766 linhas, 13 métodos): 0 ocorrências de `releaseUsing`, `UseAnim`, `getUseDuration` e `Cooldown` (verificação 2026-12-16);
  - (b) Corpus de 351 classes (`scratch/cat-analyses-extra/all-classes.txt`): `VOID_SPEAR` e `Player_Ancient_Spear_Entity` → **0 hits**; `releaseUsing`/`UseAnim` existem apenas em **outras** classes de arma do provider (Astrape, Brontes, Bulwark_of_the_flame, Ceraunus, Coral_*, Cursed_bow, Gauntlet_*, Laser_Gatling, Meat_Shredder, Soul_Render, The_*, Tidal_Claws, *_Assault_SHoulder_Weapon, Wrath_of_the_desert); `THROWN_ANCHOR` (`ModDataComponents`, id `thrown_anchor`) ocorre só em `Ceraunus`; `HEAVY_SMASH` (`ModSounds`, id `heavy_smash`) ocorre em `Ceraunus`, `Brontes_Entity`, `Player_Ceraunus_Entity`. Nenhum desses contratos pertence a `Ancient_Spear`.
  - (c) Seções de registro `ModItems`/`ModEntities`/`ILeftClick`/`Cataclysm_Weapon` (`scratch/moditems_entities.txt`): sem referência a lança "void".
  - O `STATE` da `Sandstorm_Projectile` é flag de spawn/despawn (evidência: `scratch/sandstorm_proj.txt`).

---

**Comandos reproduzíveis**:
- `javap -classpath "<jar>" -p -s -c com.github.L_Ender.cataclysm.items.Ancient_Spear` → `scratch/cat-analyses/ancient-spear-full.txt`
- `javap -classpath "<jar>" -p -s -c com.github.L_Ender.cataclysm.event.ServerEventHandler` → `scratch/cat-analyses/server-event-handler-full.txt` (`onPlayerInteract2`, offsets 0–111+ do método)
- `javap -classpath "<jar>" -p -s -c com.github.L_Ender.cataclysm.items.Cataclysm_Weapon` → `scratch/cat-analyses/cataclysm-weapon-full.txt` (`createAttributes`)
- `javap -classpath "<jar>" -p -s -c com.github.L_Ender.cataclysm.util.AttributeUtils` → `scratch/cat-analyses/attribute-utils.txt` (`mergeAttributes`)
- Seção `Sandstorm_Projectile`: `scratch/sandstorm_proj.txt` (extraída de `scratch/cat-analyses-extra/all-classes.txt`)
- Seção de config `CMCommonConfig$AncientSpear` + `CommonConfig$AncientSpear`: `all-classes.txt` (extractor: `scratch/show_config.py AncientSpear`)

**Data da certificação**: 2026-12-16.
