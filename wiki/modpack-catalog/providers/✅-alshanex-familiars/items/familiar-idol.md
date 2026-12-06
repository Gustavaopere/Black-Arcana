# Familiar Idol

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:familiar_idol`, ItemRegistry.<clinit> @1227; stack 1; UNCOMMON; construtor direto vinculado em @1230. Superclasse `io/redspace/ironsspellbooks/item/weapons/StaffItem`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Estende StaffItem; construtor passa FamiliarsStaffTier.FAMILIAR_IDOL a ExtendedSwordItem.createAttributes. Valores do tier e consumidor detalhados abaixo. Não presumir bônus ou invocação. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Loot origin_island.

- `data/alshanex_familiars/loot_table/archaeology/origin_island.json` SHA-256 `1474563e44e6da436670ae701ed5a2f03fc4559e696b234e7a6539f28d9506a1`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.<init>()V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `4d6bd06fa3cc82666d2c01dd2ea1bf9522046e57603eb051ea24bc2d4219ba0e`; offsets 1, 4, 5, 8, 11, 14, 17, 20, 23, 28, 31, 35, 38, 40, 43.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.createGeoRenderer(Ljava/util/function/Consumer;)V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `db765984fe3ccadbe1c49be39aa0bddc0315ceed75b411025f47c685b7539ea3`; offsets 6, 9.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.registerControllers(Lsoftware/bernie/geckolib/animation/AnimatableManager$ControllerRegistrar;)V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `6c61e74cae012be7e1d0c546cdfe4df93945cd9afcacdeb0bc916c6db565fc71`; offsets 6, 8, 10, 15, 18, 21.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.idlePredicate(Lsoftware/bernie/geckolib/animation/AnimationState;)Lsoftware/bernie/geckolib/animation/PlayState;` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `9186c66c0b6c8a27f9a4e60d4afbc694d701472ab23fb0c9335777091999eda7`; offsets 1, 5, 8, 11.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.getAnimatableInstanceCache()Lsoftware/bernie/geckolib/animatable/instance/AnimatableInstanceCache;` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `467a97148fa9d245fc85693c97f83c6dab9a7e191883cab77106c605b83a67ca`; offsets 1.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Contrato estático fechado no complemento abaixo. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Tier, aplicação e consumidores — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/alshanex_familiars/util/FamiliarsStaffTier.<clinit>()V`, code SHA-256 `7e0b1023ad60c526ea29e839a13d1b1bec64e2e497d5b51475902e0980cecd9e`, constrói FAMILIAR_IDOL com damage=7, speed=-3 e três AttributeContainer: FAMILIAR_DAMAGE +0,15 (@18–27), COOLDOWN_REDUCTION +0,05 (@37–46), SPELL_POWER +0,05 (@56–65), todos ADD_MULTIPLIED_BASE. O construtor `(FF[Lio/redspace/ironsspellbooks/item/weapons/AttributeContainer;)V` guarda damage/speed/attributes (@6/11/16). `ExtendedSwordItem.createAttributes(Lio/redspace/ironsspellbooks/item/weapons/IronsWeaponTier;)Lnet/minecraft/world/item/component/ItemAttributeModifiers;`, code SHA-256 `b020eadb7618ed6ad836c45cbf5ca5933e7dcb45cb6bc03c20be6a88af672040`, aplica ATTACK_DAMAGE +7 e ATTACK_SPEED −3 por ADD_VALUE, @3–58, e os três containers @63–118, todos MAINHAND. Não confundir +7 de modificador com dano final nem −3 com velocidade final. Sem mana/cooldown próprios, alvo primário é o portador; atributos alimentam os consumidores nativos de ataque, magia e cooldown do host.

`FamiliarsLib FDamageSources.preHitEffects(Lnet/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent;)V` code SHA-256 `37e0767bb9f07c3c44dcedcfe10e6c222d816150548454b6c587ad819430e75d`: resolve AbstractSpellCastingPet pela fonte direta ou indireta, cancela dano ao dono e multiplica amount pelo FAMILIAR_DAMAGE efetivo do summoner (@105–118). A base declarada é 1; somente o modificador isolado eleva a 1,15. Outros modificadores e handlers alteram o resultado; [atributos e consumidores](../systems/familiologist-attribute-sharing.md), [cooldown](cracked-hourglass.md). Não é invocação independente nem prova de kill/Mastery. Aquisição por tabela stock de arqueologia acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.
