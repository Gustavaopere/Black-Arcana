# Familiar Idol

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:familiar_idol`, ItemRegistry.<clinit> @1227; stack 1; UNCOMMON; construtor direto vinculado em @1230. Superclasse `io/redspace/ironsspellbooks/item/weapons/StaffItem`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Estende StaffItem; construtor passa FamiliarsStaffTier.FAMILIAR_IDOL a ExtendedSwordItem.createAttributes. Valores do tier e consumidor ainda pendentes. Não presumir bônus ou invocação. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Loot origin_island.

- `data/alshanex_familiars/loot_table/archaeology/origin_island.json` SHA-256 `1474563e44e6da436670ae701ed5a2f03fc4559e696b234e7a6539f28d9506a1`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.<init>()V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `4d6bd06fa3cc82666d2c01dd2ea1bf9522046e57603eb051ea24bc2d4219ba0e`; offsets 1, 4, 5, 8, 11, 14, 17, 20, 23, 28, 31, 35, 38, 40, 43.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.createGeoRenderer(Ljava/util/function/Consumer;)V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `db765984fe3ccadbe1c49be39aa0bddc0315ceed75b411025f47c685b7539ea3`; offsets 6, 9.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.registerControllers(Lsoftware/bernie/geckolib/animation/AnimatableManager$ControllerRegistrar;)V` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `6c61e74cae012be7e1d0c546cdfe4df93945cd9afcacdeb0bc916c6db565fc71`; offsets 6, 8, 10, 15, 18, 21.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.idlePredicate(Lsoftware/bernie/geckolib/animation/AnimationState;)Lsoftware/bernie/geckolib/animation/PlayState;` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `9186c66c0b6c8a27f9a4e60d4afbc694d701472ab23fb0c9335777091999eda7`; offsets 1, 5, 8, 11.
- `net/alshanex/alshanex_familiars/item/familiar_idol/FamiliarIdolStaff.getAnimatableInstanceCache()Lsoftware/bernie/geckolib/animatable/instance/AnimatableInstanceCache;` — class SHA-256 `0cc230737552bb67677ab1551d2e4fc0067be885b0906a95900d1858959024c3`; code SHA-256 `467a97148fa9d245fc85693c97f83c6dab9a7e191883cab77106c605b83a67ca`; offsets 1.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas acima impedem promoção do contrato. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
