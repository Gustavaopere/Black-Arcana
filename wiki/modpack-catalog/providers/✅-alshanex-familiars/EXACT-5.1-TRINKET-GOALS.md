# Talismãs 5.1 — construção de goals e consumidor de qualidade

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648), success, publishers pinados; [ciclo comum](EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum). Sem inferência de igualdade binária local ou QA física.

`net/alshanex/familiarslib/entity/AbstractSpellCastingPet.getOriginalQualityValues()[F` — class SHA-256 `cd6e50db1ec21d2f519336d89a644ddefefa2c45eb5f0386c02b9f7a44eebc57`; code SHA-256 `a8b77fe97c2ffe8dacad003c0fd00f14cff3e82524e9dd589f2b2dc123cff196` retorna [0,1; 0,3]; `net/alshanex/familiarslib/entity/AbstractSpellCastingPet.getTrinketQualityValues()[F` — class SHA-256 `cd6e50db1ec21d2f519336d89a644ddefefa2c45eb5f0386c02b9f7a44eebc57`; code SHA-256 `fee30d5c407f798b936a431c884b100d3618f64d55f4c94701f95cb183438a79` retorna [0,4; 0,6]. São defaults da base, não atribuir a subclasses até verificar cadeia de overrides.

`io/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal.setSpellQuality(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `991b895e51214c5a23279d7cd8a8496f34d5598906274f2b90ab77d7ee3f60d2`; code SHA-256 `386ba48bae64ab9dc385e3aaee13f1bcaea86dbd89b0bc68410252350982e740` armazena min/max. `io/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal.doSpellAction()V` — class SHA-256 `991b895e51214c5a23279d7cd8a8496f34d5598906274f2b90ab77d7ee3f60d2`; code SHA-256 `9b083d295c66fa1ae9fe254391d437fe6b374f3af6bb799af064002613a705aa`: @78–115 level=max(1,trunc(maxLevel×lerp(random.nextFloat(),minQuality,maxQuality))); @129 shouldAIStopCasting; @141 initiateCastSpell se permitido; flee cooldown=7+castTime. Ramo single-use @1–74 tem flag, delay≤0, spell não NONE e nível armazenado, separado da fórmula normal. `io/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal.setSingleUseSpell(Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `991b895e51214c5a23279d7cd8a8496f34d5598906274f2b90ab77d7ee3f60d2`; code SHA-256 `5aa274ae060f655914ba791626034aa05dac9266ae30a956774832d7da85d2c5` usa nextIntBetweenInclusive para delay e nível. Não extrapolar para Warlock/goal voador sem dispatch confirmado.

| Familiar | Goal | Speed | Intervalo passado (ticks) | Single-use | Delay (ticks) | Nível |
|---|---|---:|---|---|---|---|
| Archmage | FlyingWizardAttackGoal | 1 | 30–40 | RAY_OF_FROST | 160–300 | 3–5 |
| Bard | WizardAttackGoal | 1.25 | 40–50 | hymn_of_hope | 1400–1800 | 2–4 |
| Cleric | WizardAttackGoal | 1.25 | 50–75 | GREATER_HEAL | 800–1000 | 1 |
| DragonWarrior | FlyingSkirmisherAttackGoal | 1.25 | 40–50 | MAYHEM | 2000–2400 | F2I; operandos pendentes |
| Druid | WizardAttackGoal | 1.25 | 100–150 | ROOT | 340–400 | 8–10 |
| Frostling | WizardAttackGoal | 1.25 | 40–60 | ICE_AGE | 400–600 | F2I; operandos pendentes |
| Hunter | WizardAttackGoal | 1 | 30–40 | ARROW_VOLLEY | 150–300 | 3–6 |
| Illusionist | WizardAttackGoal | 1 | 40–60 | SUMMON_VEX | 2000–3000 | 1–4 |
| Mage | FlyingWizardAttackGoal | 1 | 40–60 | LIGHTNING_BOLT / MEGIDO | 160–300 / 400–500 | F2I; operandos pendentes |
| Necromancer | WizardAttackGoal | 1 | 60–100 | RAISE_DEAD | 2000–3000 | 1–4 |
| Plague | WizardAttackGoal | 1.25 | 50–75 | HEAL | 400–500 | 4–5 |
| Scorcher | WizardAttackGoal | 1.25 | 50–75 | HIKEN | 400–500 | F2I; operandos pendentes |
| Summoner | FlyingWizardAttackGoal | 1 | 80–120 | SUMMON_SHADOW | 200–400 | 1–4 |

## Localizadores produtores

- `net/alshanex/alshanex_familiars/entity/ArchmagePetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `0789156cafc5a00579f4a8101c59bb7bba6e28d4733e9b809502fea05782e5d2`; code SHA-256 `f031ee60047d101d5a62917b9e1c59bbb254820484556f3852a48c10d963944a`; offsets 3, 10, 18, 26, 46, 55, 60, 92, 104.
- `net/alshanex/alshanex_familiars/entity/BardPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `9043b00cbf982d6e270a570bae74cd9e821d8fa4c73ad4e16f83f87b6a2a5cb0`; code SHA-256 `126dd33d6558f46211888932286087bd46588c34e83eead032e5c729919688bb`; offsets 3, 10, 18, 26, 73, 82.
- `net/alshanex/alshanex_familiars/entity/ClericPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`; code SHA-256 `99d5b4b48e6549f826f24a8880f779bc6c5d4a934079740bc013f5e5bd83c3ee`; offsets 3, 10, 18, 26, 75, 84.
- `net/alshanex/alshanex_familiars/entity/DragonWarriorPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; code SHA-256 `8e2ea1fca6cbb1a4894b9b413191b03ab8fb03cd68d6af0ec884cb6d1f9e44f2`; offsets 3, 10, 18, 26, 58, 64, 98, 151, 200, 205.
- `net/alshanex/alshanex_familiars/entity/DruidPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `b2b5135d86b37abe7450286685c1ed2020f5a30f47e34cd603e20b4971e12302`; code SHA-256 `911934948600e421e825b8d5b5b77b72a003972a8944a77845ac14cc290a6934`; offsets 3, 10, 18, 26, 78, 87.
- `net/alshanex/alshanex_familiars/entity/FrostlingPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`; code SHA-256 `3044c8343440f675f2a3549843e6d444204228d58f783607b517193f9893542b`; offsets 3, 10, 18, 26, 77, 86.
- `net/alshanex/alshanex_familiars/entity/HunterPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `b459dcd0563c5a1571180be2a58bc48e347233554b0a0912076d4aee320ad0c7`; code SHA-256 `3a3cc035f639ab06e52492130c00f057a309779a40b0bdab60247a81767992f0`; offsets 3, 10, 18, 26, 74, 83.
- `net/alshanex/alshanex_familiars/entity/IllusionistPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`; code SHA-256 `93bbc7342b15b3d92e8cf7e944efccaccc1effc76f7936036252caaf60505378`; offsets 3, 10, 18, 26, 73, 82.
- `net/alshanex/alshanex_familiars/entity/MagePetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`; code SHA-256 `737bcee6b5461054d32ff07c809d8dd408e2f235a5f5cda3a8f0784df4332729`; offsets 3, 10, 18, 26, 46, 55, 60, 94, 118, 127.
- `net/alshanex/alshanex_familiars/entity/NecromancerPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`; code SHA-256 `16e1f12df6504568f43c3b8c51a5c619017b404d8cd6a52f72c170d120062e1f`; offsets 3, 10, 18, 26, 73, 82.
- `net/alshanex/alshanex_familiars/entity/PlaguePetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `137165ab7bea8d36a77a4672fa2c355123b64ccc2724635240604e9d77c8ce51`; code SHA-256 `b5c4f8d11c1a6e5a26177b914e804cbddb65236be8e4b11317f877c5197561c0`; offsets 3, 10, 18, 26, 75, 84.
- `net/alshanex/alshanex_familiars/entity/ScorcherPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `f74ee504a9e943f570edb552f17a63c7cacc7d62d90938b134f92e49abb9000f`; code SHA-256 `9020784a041b8e5085f1d88dafa0e2238212bb77adf1f4fa8777e1779b5b958a`; offsets 3, 10, 18, 26, 77, 86.
- `net/alshanex/alshanex_familiars/entity/SummonerPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `2dee019a76d06e5d6bfadf83a3106b1114fc94c597b9002f838f99e7678bdb05`; code SHA-256 `b0da73c5f61632b512b7ee4dbff2069e32c8ecc0f78b27b7bfed00d808504af8`; offsets 3, 10, 18, 26, 46, 55, 60, 92, 104.

Argumentos não equivalem a cooldown garantido. Mage tem duas chamadas single-use; efeito da segunda depende do dispatch. F2I não comprova operandos nesta sonda. Não inferir Mastery por tick ou troca de goal. NO_MUTATION, fail-closed.

## Ingredientes legados

Life Gem e Rusty Helmet: construtores Item stack 16 sem componente de consumo; appendHoverText declara Unusable em vermelho/itálico. Conversão já documentada nas fichas Life Fruit II e Armor Plate III. Não contar nova ação de perk por simples ingrediente legado, salvo consumidor independente comprovado.
