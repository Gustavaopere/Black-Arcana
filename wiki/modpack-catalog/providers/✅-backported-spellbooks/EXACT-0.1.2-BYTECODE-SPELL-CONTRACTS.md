# Backported Spellbooks 0.1.2 — contratos declarados de seis spells no bytecode SHA-exato

**Escopo:** seis contratos técnicos estáticos de nível 2, lidos do JAR físico instalado. **+0 novas identidades**: as seis raízes já estavam provadas como `COUNTED_EXACT` no registro binário ([dossiê de registro](EXACT-BINARY-SPELLS-0.1.2.md)). Valores abaixo são **declarados no `<init>`**, não custo debitado, config implantada ou resultado de gameplay.

## Artefato e reprodutibilidade

- Artefato: `backportedspellbooks-0.1.2.jar`, **209868 bytes**.
- SHA-1 `747847c1f38c73250ebac05ea06b41a381187850`; SHA-256 `79043d11518e07d8076519ecb2a46598b9f1139903be5b7791cc577825357efe`.
- Modlist física (`neoforge-rpg-skilltree/main@06ec1d1d586d4fc3cf957223cfc9ac30077f2875`, posição #63): mesmo SHA-1 — sem escolha silenciosa de versão.
- Divergência documentada e não corrigida artificialmente: arquivo/publicação `0.1.2`, metadata `META-INF/neoforge.mods.toml` `version="0.1.0"`. Ambas as grafias permanecem registradas.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\backportedspellbooks-0.1.2.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
jar tf $jar
javap -classpath $jar -p -c -constants net.redreaper.backported_spellbooks.spells.nature.<Classe>
```

## Valores declarados (offsets do `<init>` e de `getCastType`)

| ID | Classe | Rarity | Escola | Nível máx. | Cooldown | Mana base/por nível | Power base/por nível | Cast time | CastType |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| `backportedspellbooks:slime_aspect` | `AspectOfTheSlimeSpell` | RARE | `SchoolRegistry.NATURE_RESOURCE` | 5 (off 36) | 90.0d (42) | 35 / 5 (75 / 53) | 20 / 5 (59 / 64) | 0 (69) | INSTANT |
| `backportedspellbooks:pale_thorn` | `PaleThornSpell` | COMMON | `ModSpellSubSchool.PALE_FLORA_RESOURCE` | 5 (36) | 10.0d (42) | 25 / 15 (76 / 54) | 6 / 1 (60 / 65) | 0 (70) | INSTANT |
| `backportedspellbooks:resin_spray` | `ResinSpraySpell` | COMMON | `ModSpellSubSchool.PALE_FLORA_RESOURCE` | 10 (37) | 12.0d (43) | 5 / 1 (75 / 54) | 0 / 1 (59 / 64) | 100 (70) | CONTINUOUS |
| `backportedspellbooks:sulfur_bomb` | `SulfurBombSPell` | UNCOMMON | `SchoolRegistry.NATURE_RESOURCE` | 8 (37) | 12.0d (43) | 30 / 5 (77 / 54) | 8 / 3 (60 / 65) | 20 (71) | LONG |
| `backportedspellbooks:sulfur_clouds` | `SulfurCloudSpell` | RARE | `SchoolRegistry.NATURE_RESOURCE` | 10 (37) | 16.0d (43) | 50 / 5 (77 / 54) | 15 / 1 (60 / 65) | 45 (71) | LONG |
| `backportedspellbooks:sulfur_release` | `SulfurReleaseSpell` | COMMON | `SchoolRegistry.NATURE_RESOURCE` | 5 (36) | 60.0d (42) | 90 / 22 (77 / 54) | 6 / 3 (60 / 65) | 24 (71) | LONG |

Cada `<init>` constrói `ResourceLocation.fromNamespaceAndPath("backportedspellbooks", <id>)` (off 5/7/9) e chama `DefaultConfig.setMinRarity`, `setSchoolResource`, `setMaxLevel`, `setCooldownSeconds` e `build`; em seguida grava `manaCostPerLevel`, `baseSpellPower`, `spellPowerPerLevel`, `castTime` e `baseManaCost` via `putfield`. `getCastType()` retorna a constante `CastType` indicada. A grafia `SulfurBombSPell` é a do binário.

## Fronteira do contrato

- **Provado:** identidade, escola declarada, rarity, nível máximo, cooldown, mana, power e cast time **declarados** no JAR SHA-exato; comportamento de impacto/nuvem e perímetro já auditados em [`EXACT-BINARY-BOMB-THORN-0.1.2.md`](EXACT-BINARY-BOMB-THORN-0.1.2.md).
- **Não provado:** config efetiva do pack, multiplicadores e custo debitado pelo host Iron's, níveis/powers extremos, recipes/aquisição, networking, multiplayer, QA físico e qualquer hook mutador seguro. Números da fonte de referência em `SPELLS-AND-IRON-RUNTIME.md` não são convertidos aqui em valores instalados.
- **Autoridade:** Iron's conserva cast, mana, cooldown e configuração; o addon conserva efeitos e entidades; Black Arcana não replica settlement nem cobra custo extra.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
