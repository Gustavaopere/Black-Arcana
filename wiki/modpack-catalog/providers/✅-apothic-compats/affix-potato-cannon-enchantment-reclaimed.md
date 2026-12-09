# Affix Potato Cannon Enchantment Reclaimed

**Estado:** ⚠️ pendente ligação efetiva da consulta de encantamento.

## Identidade

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, AA 2.10.1, Placebo 9.9.2, Create 6.0.10. Registro apotheosis:affix; regular e ancient IDs distintos, não casts. Ancient Reforging ausente na modlist pinada. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md).

## `apothic_compats:potato_cannon/enchantment/reclaimed`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/enchantment/reclaimed.json), blob `20404435e701cae3d129ea15ba3ff469b690c2ea`.
- Codec `apotheosis:enchantment`; enchantment `create:potato_recovery`, mode `single (default)`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"}]`, definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:epic | 6 a 8; step 0.25 |
| apotheosis:mythic | 8 a 10; step 0.25 |

## `apothic_compats:potato_cannon/enchantment/ancient/reclaimed`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/enchantment/ancient/reclaimed.json), blob `097edba9322eb1572f345296c560bf54057c58d8`.
- Codec `apotheosis:enchantment`; enchantment `create:potato_recovery`, mode `single (default)`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"ability","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 10 a 14; step 0.25 |

## Causalidade, targeting e parâmetros

Consulta nativa de nível efetivo; não escrever nível persistente extra.

[EnchantmentAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java), blob f46303570f52cf73034668b851a44e241a320d4a: GetEnchantmentLevelEvent, L=int(StepFunction); SINGLE eleva enchantment selecionado por L, EXISTING só se nível >0, GLOBAL incrementa existentes; modo do JSON prevalece (default SINGLE). [Create potato_recovery JSON](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/generated/resources/data/create/enchantment/potato_recovery.json), blob 76f9274c1d6c25e2b5afada55e443292bb366a0c, max_level3 (não confundir com cap de runtime de nível efetivo), efeito ammo_use com requisito match_tool items vazio. [PotatoProjectileEntity](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/equipment/potatoCannon/PotatoProjectileEntity.java) setEnchantmentEffectsFromCannon lê cannon.getEnchantmentLevel(POTATO_RECOVERY); se R>0, recoveryChance=0.125+R*0.125, sem clamp explícito. R>=7 torna chance>=1 na comparação random.nextDouble()<=chance, condicionado ao nível realmente entregue ao método. Só primeiro projétil em split mantém chance; NBT Recovery float. onHitBlock, se !type.onBlockHit e servidor, sorteia recuperação; onHitEntity após gates/hurt aceito, se !type.onEntityHit e servidor, sorteia; recupera stack.copyWithCount(1), senão dropStack nativo. Não garante recuperar em todo impacto; não confundir com disparo sem gasto. Pendente confirmar no NeoForge 21.1.250 a ligação getEnchantmentLevel→GetEnchantmentLevelEvent e limite do upgrade de níveis para certificar.

[StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default step .01; constante independente de L. L normal [0,1), persistido até 2. Peso relativo, não chance absoluta.

## Custos, estado e interoperabilidade

Não é spell/cast autônomo; sem mana ou charges próprias. CD de efeito conforme dados e CDR do receptor; recarga/munição/desgaste de arma pertencem ao Create, affixes/raridade ao Apotheosis. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md) delimita snapshot, autoria, gates e lifecycle. Não duplicar aplicação/dano/recovery ou alterar arma/estado/cooldown. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Sem SHA-256, equivalência binária ou configuração instalada demonstrados. Reproduzir git show dos caminhos/revisões.
