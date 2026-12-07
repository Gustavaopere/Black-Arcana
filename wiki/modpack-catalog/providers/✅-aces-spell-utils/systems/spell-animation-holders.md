# ASSpellAnimations — 27 holders de animação

**Classe:** `spells/ASSpellAnimations.java`. **Tipo:** metadados `AnimationHolder` de apresentação de spells/combat; **não** 27 magias ou 27 registros de skills. **Estado:** ✅ contrato técnico estático source-pinned; hook e QA não homologados.

## Identidade Java → resource path

Todos são `new AnimationHolder(AcesSpellUtils.id(path), boolean)`; `AcesSpellUtils.MOD_ID=aces_spell_utils` no source. A coluna final reproduz o booleano do construtor, sem inferir significado não documentado.

A mesma classe expõe `public static ResourceLocation ANIMATION_RESOURCE = aces_spell_utils:animation` (campo não final); ele não é um 28º holder nem um registro de spell. O asset source correspondente às animações está em [`assets/aces_spell_utils/player_animation/casting_animations.json`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/assets/aces_spell_utils/player_animation/casting_animations.json); existência no source não comprova carregamento, prioridade ou paridade com o JAR instalado.

| Constante Java | ResourceLocation | Bool |
|---|---|---|
| `ANIMATION_CLAP` | `aces_spell_utils:clap` | `true` |
| `ANIMATION_GAOLER_SUMMON` | `aces_spell_utils:gaoler_summon` | `true` |
| `ANIMATION_MALEVOLENT_HAND_SIGN` | `aces_spell_utils:malevolent_hand_sign` | `true` |
| `ANIMATION_MALEVOLENT_HAND_SIGN_RELEASE` | `aces_spell_utils:malevolent_hand_sign_release` | `true` |
| `ANIMATION_CHARGE_GUN` | `aces_spell_utils:charge_gun` | `true` |
| `ANIMATION_CHARGE_GUN_RELEASE` | `aces_spell_utils:charged_gun_release` | `true` |
| `ANIMATION_CHARGE_GUN_FULL` | `aces_spell_utils:full_gun_shoot` | `true` |
| `ANIMATION_SIMPLE_SHOOT` | `aces_spell_utils:simple_shoot` | `true` |
| `ANIMATION_CHARGED_GROUND_SLAM` | `aces_spell_utils:charged_ground_slam` | `true` |
| `ANIMATION_CONSTRUCT_SUMMON` | `aces_spell_utils:construct_summon` | `true` |
| `ANIMATION_WRATH_ROAR` | `aces_spell_utils:wrathful_roar` | `true` |
| `ANIMATION_DEFENSIVE_SWORD_STANCE_START` | `aces_spell_utils:sword_stance_start` | `true` |
| `ANIMATION_DEFENSIVE_SWORD_STANCE_FINISH` | `aces_spell_utils:sword_stance_finish` | `true` |
| `ANIMATION_POWERFUL_SWORD_SLASH` | `aces_spell_utils:powerful_sword_slash` | `true` |
| `ANIMATION_RIGHT_HORIZONTAL_SWORD_SLASH` | `aces_spell_utils:right_horizontal_slash_one_handed` | `true` |
| `ANIMATION_LEFT_HORIZONTAL_SWORD_SLASH` | `aces_spell_utils:left_horizontal_slash_one_handed` | `true` |
| `ANIMATION_RUDE_BUSTER_SLASH` | `aces_spell_utils:rude_buster_slash` | `true` |
| `ANIMATION_GROUND_FIST_SLAM` | `aces_spell_utils:ground_fist_slam` | `true` |
| `ANIMATION_SNOWGRAVE_START` | `aces_spell_utils:snowgrave_spell_cast_start` | `true` |
| `ANIMATION_SNOWGRAVE_STOP` | `aces_spell_utils:snowgrave_spell_cast_stop` | `true` |
| `ANIMATION_SPELL_PUNCH` | `aces_spell_utils:impact_punch` | `true` |
| `ANIMATION_OVERHEAD_SWING_START` | `aces_spell_utils:overhead_swing_start` | `true` |
| `ANIMATION_OVERHEAD_SWING_FINISH` | `aces_spell_utils:overhead_swing_finish` | `true` |
| `ANIMATION_RIGHT_HANDED_PUNCH` | `aces_spell_utils:right_handed_punch` | `true` |
| `ANIMATION_LEFT_HANDED_PUNCH` | `aces_spell_utils:left_handed_punch` | `true` |
| `ANIMATION_RAPID_PUNCH_LOOP` | `aces_spell_utils:punch_flurry` | `false` |
| `ANIMATION_SPIN_SLASH_LOOP` | `aces_spell_utils:spin_slash_loop` | `false` |

## Limites para perks, animação e Epic Fight

A classe fornece identificadores/holders; **não** especifica range, alvo, hitbox, dano, mana, cooldown ou duração. Não comprova que todos os paths possuem asset carregável no JAR físico nem que Epic Fight os aceita diretamente. O par `ANIMATION_CHARGE_GUN_RELEASE` → `charged_gun_release` é a grafia efetiva (não `charge_gun_release`). Os dois últimos holders têm bool `false`; o contrato host foi conferido abaixo: false solicita HOLD_ON_LAST_FRAME, não LOOP.

**Fonte exata:** [`spells/ASSpellAnimations.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ASSpellAnimations.java). Próxima QA: assets, consumidor, prioridade/overrides, blending, multiplayer, sincronização servidor-cliente e compatibilidade Epic Fight 1.21.1.

**Proveniência:** AceTheEldritchKing/Aces_Spell_Utils @ `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, source `1.2.7.2-1.21.1`. O catálogo físico referencia `aces_spell_utils-1.2.7.2-1.21.1.jar`, sem prova independente de paridade classfile. Build desta revisão usa Iron's `3.16.2`, versus pack `3.16.4`.

**Gate:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Não gera spell registrado, proc, atributo, perk ou adapter novo. Black Arcana preserva seu runtime mágico; Iron's controla casting/mana/cooldown dos seus spells; RPG Skill Tree controla progressão somente via contrato real.

## Contrato técnico estático — revisão 06/12/2026

- **Identidade:** ASSpellAnimations fornece 27 constantes AnimationHolder e campo público não-final ANIMATION_RESOURCE aces_spell_utils:animation; não são registros de spell.
- **Causalidade:** Construtor Iron's 3.16.4 AnimationHolder(ResourceLocation,boolean) delega ao overload com animatesLegs=false; playerAnimation armazena ResourceLocation, geckoAnimation usa RawAnimation.begin().then(path, loopType), isPass=false. getForMob()/getForPlayer() retornam Optional dos campos.
- **Parâmetros:** 25 holders true solicitam PLAY_ONCE; punch_flurry e spin_slash_loop false solicitam HOLD_ON_LAST_FRAME (não LOOP). Todos animatesLegs=false pelo overload. Asset player_animation é separado da semântica Gecko. Confronto com asset player_animation: clap: animation_length=0.2917, loop=omitido; gaoler_summon: animation_length=1.25, loop=hold_on_last_frame; malevolent_hand_sign: animation_length=1, loop=hold_on_last_frame; malevolent_hand_sign_release: animation_length=0.745, loop=omitido; charge_gun: animation_length=1.5, loop=hold_on_last_frame; charged_gun_release: animation_length=0.7917, loop=omitido; full_gun_shoot: animation_length=2.4583, loop=omitido; simple_shoot: animation_length=0.8483, loop=omitido; charged_ground_slam: animation_length=1.9167, loop=omitido; construct_summon: animation_length=0.625, loop=true; wrathful_roar: animation_length=1.7064, loop=omitido; sword_stance_start: animation_length=2.25, loop=hold_on_last_frame; sword_stance_finish: animation_length=2.25, loop=omitido; powerful_sword_slash: animation_length=3.9583, loop=omitido; right_horizontal_slash_one_handed: animation_length=0.5846, loop=omitido; left_horizontal_slash_one_handed: animation_length=0.5846, loop=omitido; rude_buster_slash: animation_length=1, loop=omitido; ground_fist_slam: animation_length=0.754, loop=omitido; snowgrave_spell_cast_start: animation_length=2.4224, loop=hold_on_last_frame; snowgrave_spell_cast_stop: animation_length=1.4167, loop=omitido; impact_punch: animation_length=0.5, loop=omitido; overhead_swing_start: animation_length=0.6667, loop=true; overhead_swing_finish: animation_length=0.5833, loop=omitido; right_handed_punch: animation_length=0.4017, loop=omitido; left_handed_punch: animation_length=0.4017, loop=omitido; punch_flurry: animation_length=0.5833, loop=true; spin_slash_loop: animation_length=0.5, loop=true. Não inferir playback pelo mero nome.
- **Targeting:** Apresentação de entidade/player animado; não define seleção de alvo, hitbox, alcance ou AOE.
- **Custos:** Sem cast, dano, mana cost, cooldown, estado de combate ou duração de spell. animation_length do JSON é parâmetro visual, não cast time.
- **Estado, autoria e integração:** API de holder e resource identity; consumidores externos decidem start/end/cancel. Não converter frames em dano ou Mastery, não inferir compatibilidade Epic Fight. NO_MUTATION; QA carregamento, blending, sync e integração física.
- **Reprodução:** [ASSpellAnimations.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/spells/ASSpellAnimations.java), [casting_animations.json](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/assets/aces_spell_utils/player_animation/casting_animations.json). Fontes textuais Ace e ficha anterior SHA-256 conferidos com manifesto. Host https://github.com/iron431/Irons-Spells-n-Spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/api/util/AnimationHolder.java ; 27 IDs confrontados com asset. Sem inferir execução física ou equivalência binária.
- **Proveniência:** Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`; SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. [Proveniência](../EVIDENCE-AND-PROVENANCE.md), [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; build Ace 3.16.2, host declarado 3.16.4. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
