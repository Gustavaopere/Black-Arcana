# Affix Potato Cannon Enchantment Reclaimed

**Estado:** ✅ contrato técnico estático certificado (fonte pinada e SHA-1 declarado).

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

[EnchantmentAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/EnchantmentAffix.java), blob f46303570f52cf73034668b851a44e241a320d4a: GetEnchantmentLevelEvent, L=int(StepFunction); SINGLE eleva enchantment selecionado por L, EXISTING só se nível >0, GLOBAL incrementa existentes; modo do JSON prevalece (default SINGLE). [Create potato_recovery JSON](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/generated/resources/data/create/enchantment/potato_recovery.json), blob 76f9274c1d6c25e2b5afada55e443292bb366a0c, max_level3 (não confundir com cap de runtime de nível efetivo), efeito ammo_use com requisito match_tool items vazio. [PotatoProjectileEntity](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/equipment/potatoCannon/PotatoProjectileEntity.java) setEnchantmentEffectsFromCannon lê cannon.getEnchantmentLevel(POTATO_RECOVERY); se R>0, recoveryChance=0.125+R*0.125, sem clamp explícito. R>=7 torna chance>=1 na comparação random.nextDouble()<=chance, condicionado ao nível realmente entregue ao método. Só primeiro projétil em split mantém chance; NBT Recovery float. onHitBlock, se !type.onBlockHit e servidor, sorteia recuperação; onHitEntity após gates/hurt aceito, se !type.onEntityHit e servidor, sorteia; recupera stack.copyWithCount(1), senão dropStack nativo. Não garante recuperar em todo impacto; não confundir com disparo sem gasto. A ligação de gameplay e o limite do mapa efetivo estão comprovados abaixo.

[StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default step .01; constante independente de L. L normal [0,1), persistido até 2. Peso relativo, não chance absoluta.

## Custos, estado e interoperabilidade

Não é spell/cast autônomo; sem mana ou charges próprias. CD de efeito conforme dados e CDR do receptor; recarga/munição/desgaste de arma pertencem ao Create, affixes/raridade ao Apotheosis. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md) delimita snapshot, autoria, gates e lifecycle. Não duplicar aplicação/dano/recovery ou alterar arma/estado/cooldown. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Sem SHA-256, equivalência binária ou configuração instalada demonstrados. Reproduzir git show dos caminhos/revisões.

## Fechamento N2 — consulta efetiva em NeoForge 21.1.250

A revisão NeoForge [327897179428559b4dd7fd29ef3f9f83aa40452f](https://github.com/neoforged/NeoForge/commit/327897179428559b4dd7fd29ef3f9f83aa40452f) foi identificada pelo changelog Maven oficial 21.1.250 e merge #3461 (ver [evidência da versão](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md)). Paths relativos ao source pinado:

- `src/main/java/net/neoforged/neoforge/common/extensions/IItemStackExtension.java` (8baef3352c1d8f46b59d619006cc804269f2e31f): `getEnchantmentLevel(Holder<Enchantment>)` consulta o item e chama `EventHooks.getEnchantmentLevelSpecific(int, ItemStack, Holder<Enchantment>)`. `IItemExtension.java` (7e6efab0abc16c71a1fb177b6b76c88490c4fef8) obtém por default o nível do componente nativo via `getTagEnchantments()`.
- `src/main/java/net/neoforged/neoforge/event/EventHooks.java` (c0202f84b30303c24e14d41eeebb5f0161c31552): lookup nulo retorna nível inicial sem evento; caso contrário inicializa mapa Mutable vazio, popula apenas o encantamento consultado, posta `GetEnchantmentLevelEvent` e retorna seu nível no mapa. Evento (f902fce284f94aeeda2dc0ecb74d545467f0707a) expõe stack, target, lookup e mapa mutável transitório, não componente persistente.
- Apotheosis 8.8.0 `AdventureEvents.enchLevels(GetEnchantmentLevelEvent)` (a932667f501bca3827cf58e25b01936e66f60093) HIGH: guarda thread-local, gems antes dos affixes; `EnchantmentAffix.getEnchantmentLevels` (f46303570f52cf73034668b851a44e241a320d4a) em SINGLE chama `upgrade` sobre o enchantment selecionado com nível corrente + magnitude truncada. Não exige que o item já esteja encantado. Outro listener pode mudar o resultado.
- MC 1.21.1: [mappings de ItemEnchantments.Mutable](https://mappings.dev/1.21.1/net/minecraft/world/item/enchantment/ItemEnchantments%24Mutable.html) correlacionam `upgrade` a Yarn `add`. Espelho decompilado terceiro `Soumeh/1.21.1-Deobfuscated@414d16968de22d168f6b636a9e8d1f80401161d7:minecraft/src/net/minecraft/component/type/ItemEnchantmentsComponent.java` (c04dd0a7b0db7920763798ca59594fdc2f14e642): `set` remove nível <=0 e limita positivo a 255; `add` somente se positivo, merge pelo maior nível entre anterior e min(novo,255). Patch NeoForge de ItemEnchantments.java não localizado nesse pin; espelho não é source oficial ou prova binária. Para L positivo e corrente C do mapa, a contribuição stock é min(C+L,255), sem cap pelo max_level 3 do JSON do encantamento. R efetivo final depende de demais listeners.

Com R>0 o Create calcula P=.125+.125R; R=6 dá .875, R>=7 torna P>=1 (sorteio sempre aceito quando o ramo de recuperação é executado). Magnitude regular epic 6–8 e mythic 8–10 antes de composição/roll persistido; não garantir recovery se o impacto falhar nos gates nativos. Nenhum encantamento gravado pelo affix; o campo de recovery do projétil captura o nível no disparo. Variante Ancient depende de mod não declarado. Não há alteração de gameplay; NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Prova estática, sem SHA-256 nem QA física.
