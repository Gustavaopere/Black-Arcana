# Ars Technica 2.7.6 — 11 identidades mágicas exatas no JAR físico

**Estado:** ✅ `COUNTED_EXACT` para **11/11 registros estáticos de glyphs**. Dez `Effect*` e um `AugmentSuperheat` foram encontrados, sem branch em `GlyphRegistry.registerGlyphs()`. Este pacote já havia sido catalogado por source: **+0** novas identidades, mínimos **1851 global / 1849 escopo** inalterados. Campanha de 39: **13/39 exatos / 26/39 pendentes**.

## Artefato oficial e validação Java 21

- Sibling modlist física #050: `ars_technica-1.21.1-2.7.6.jar` e SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`.
- Publicador [CurseForge file 7642730](https://www.curseforge.com/minecraft/mc-mods/ars-technica/files/7642730): `ars_technica-1.21.1-2.7.6.jar`, **3691171 bytes**, SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171` exatamente igual ao fingerprint físico.
- [Auditoria binária isolada #38342392322](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38342392322) **SUCCESS**, branch `audit/ars-technica-276-static-20261013`, HEAD `7b46b220e92c830c376e23fb1763c71dcae5ca41`.
- Fonte provider usada como contexto anterior: `zeroregard/Ars-Technica@bf34b58ff8908837e5894dee773d3afbd98aa3e3`. O fecho físico **não** se apoia somente na fonte; o SHA e o bytecode do JAR instalado/publicado são verificados.

## Registry e classes comprovadas

A inspeção dos binários `com.zeroregard.ars_technica.ArsTechnica` e `com.zeroregard.ars_technica.registry.GlyphRegistry` confirma a ligação entre entrypoint e `registerGlyphs()`. Onze `register(AbstractSpellPart)` encaminham os objetos à API `com.hollingsworth.arsnouveau.api.registry.GlyphRegistry.registerSpell`, sem instruções de desvio condicional no método. As 11 classes físicas declaradas abaixo existem, inicializam os IDs literais pelo helper `ArsTechnica.prefix` e usam o mod ID `ars_technica`.

| ID | Classe concreta | Tipo |
|---|---|---|
| `ars_technica:glyph_carve` | `EffectCarve` | efeito |
| `ars_technica:glyph_pack` | `EffectPack` | efeito |
| `ars_technica:glyph_polish` | `EffectPolish` | efeito |
| `ars_technica:glyph_obliterate` | `EffectObliterate` | efeito |
| `ars_technica:glyph_press` | `EffectPress` | efeito |
| `ars_technica:glyph_superheat` | `AugmentSuperheat` | augment |
| `ars_technica:glyph_fuse` | `EffectFuse` | efeito |
| `ars_technica:glyph_whirl` | `EffectWhirl` | efeito |
| `ars_technica:glyph_insert` | `EffectInsert` | efeito |
| `ars_technica:glyph_telefeast` | `EffectTelefeast` | efeito |
| `ars_technica:glyph_apply` | `EffectApply` | efeito |

Não adicionar ao denominador blocos/máquinas de Create, armaduras, data components, perk `thread_pressure`, entidades filhas nem recipes de aquisição.

## Condições não aprovadas

**⚠️ Runtime/provider-native:** Ars Technica 2.7.6 foi desenvolvido contra Ars Nouveau 5.11.0.1267 e Create 6.0.8; o modpack físico documenta Ars Nouveau 5.13.1 e Create 6.0.10. Bytecode estático não confirma execução de hooks/mixins nesse conjunto. Permanecem pendentes configuração instalada, aquisição de glyphs no Survival, mana/Source settlement, Source Motor, Transmutation Turret, inventários e fluidos de processamento, world effects, networking e multiplayer, performance e dedicados cliente/servidor. Stage 06.05 segue 🟡.

**Authority:** Ars Nouveau conserva mana, Source, spell context e glyph grammar; Create conserva processamento e cinética; Ars Technica possui apenas a ponte concreta dessas interfaces e seus efeitos; Black Arcana mantém seu próprio cast, hazards e WorldEffectPolicy. Fallback não verificado e duplo debit/proc ficam fail-closed.

**Clean-room:** provas baseadas em hashes, classe/ID e rotas de registro observáveis; não houve importação de código, bytecode ou assets de terceiros.

---

## Contratos estáticos locais 2.7.6 — bytecode SHA-exato (29/11/2026)

Esta seção materializa a auditoria anterior em evidência local reproduzível, sem reabrir `#781` nem recontar identidades. **+0 novas identidades**; as 11 fichas abaixo passam a certificado `SHA_EXACT_BINARY_BEHAVIOR` no manifesto [PERK-READY-CERTIFICATIONS.json](../../meta/PERK-READY-CERTIFICATIONS.json).

### Artefato e comandos

- Caminho autorizado: `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_technica-1.21.1-2.7.6.jar`; 3.691.171 bytes; SHA-1 `adb2641d538375f6eff6a22f0196bb330ab0b171`; SHA-256 `64b70f39f8c8ca38262c69e2b84a6494a8a11c8ef7e570d8136b1818d5d3159d`.
- `Get-FileHash -Algorithm SHA1 -LiteralPath <jar>` e `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>` confirmam os hashes acima; `jar tf <jar>` inventaria as classes e recursos sem extrair para a instalação.
- `javap -classpath <jar> -p -s -c com.zeroregard.ars_technica.glyphs.<Classe>` para cada uma das 11 classes; `javap -classpath <ars_nouveau-1.21.1-5.13.5.jar> -p -s -c com.hollingsworth.arsnouveau.api.spell.AbstractSpellPart` para o tier herdado de Insert.
- Dumps e scripts auxiliares ficam apenas em `scratch/ars-technica-276-evidence/` (`jar-tf.txt`, `javap/`, `javap-host/`, `summary.txt`, `metadata.txt`, `methods.txt`, `contract.txt`, `behavior.txt`, `summarize.py`, `metadata.py`, `methods.py`, `extract_contract.py`, `behavior.py`, `append_contracts.py`); nenhum JAR, cache ou decompilação integral é versionado.

### Prova de identidade e registro

- Os inicializadores estáticos das 11 classes contêm os literais `glyph_carve`, `glyph_pack`, `glyph_polish`, `glyph_obliterate`, `glyph_press`, `glyph_superheat`, `glyph_fuse`, `glyph_whirl`, `glyph_insert`, `glyph_telefeast`, `glyph_apply` via `ArsTechnica.prefix`, todos com mod ID `ars_technica`.
- `com.zeroregard.ars_technica.registry.GlyphRegistry.registerGlyphs()` encaminha os 11 `INSTANCE`s a `GlyphRegistry.registerSpell`, sem desvio condicional no método.
- O JAR não contém `data/ars_nouveau` com JSON de glyph; contém `assets/ars_technica/lang/en_us.json`, `zh_cn.json`, recipes/models de glyphs e `META-INF/neoforge.mods.toml`. Nenhum desses recursos altera os IDs registry-exatos acima.

### Contratos por classe (valores de bytecode, não source)

| ID | Classe | Tier | Mana | Escola(s) | Augments compatíveis | Limites declarados |
|---|---|---|---|---|---|---|
| `glyph_carve` | `EffectCarve` | ONE | 10 | Manipulation | Amplify, AOE, Dampen | Amplify=1, Dampen=1 |
| `glyph_pack` | `EffectPack` | ONE | 10 | Manipulation | Amplify, AOE, Dampen | Amplify=1, Dampen=1 |
| `glyph_polish` | `EffectPolish` | TWO | 120 | Manipulation | AOE | nenhum |
| `glyph_obliterate` | `EffectObliterate` | THREE | 100 | Manipulation | Sensitive, Amplify, Fortune | Fortune=4 |
| `glyph_press` | `EffectPress` | TWO | 100 | Manipulation | AOE, Extract, Sensitive, Superheat | nenhum |
| `glyph_superheat` | `AugmentSuperheat` | THREE | 150 | Elemental/Fire | nenhum | nenhum |
| `glyph_fuse` | `EffectFuse` | ONE | 75 | Manipulation | AOE, Superheat | nenhum |
| `glyph_whirl` | `EffectWhirl` | TWO | 40 | Manipulation, Elemental/Air | AOE, ExtendTime | nenhum |
| `glyph_insert` | `EffectInsert` | herdado (ONE no host 5.13.5) | 15 | Manipulation | AOE, Split | nenhum |
| `glyph_telefeast` | `EffectTelefeast` | TWO | 10 | Manipulation | Sensitive, Pierce | nenhum |
| `glyph_apply` | `EffectApply` | ONE | 80 | Manipulation | AOE, Pierce | nenhum |

`EffectInsert` não declara `defaultTier()`; o valor ONE é verificado no `AbstractSpellPart` do Ars Nouveau 5.13.5 instalado, não no host de compilação 5.11.0. `AugmentSuperheat` declara `getCompatibleAugments()` vazio e escola `ELEMENTAL_FIRE`. Fórmulas e consumidores (AABB `2.0+aoe`, `DEFAULT_SPEED 2.0f`×`2.5f`, grid `clamp(amp+2,1,3)`, `Fortune=4`, `drain(250)`/`hurt(...,50.0f)`, raio `1.5+0.33*aoe`, duração `360+round(40*durationMult)`, `getSuppliedHeatForCompact` com `SUPERHEATED/HEATED/NONE`, `setCanceled(true)` com contexto filho) estão nas seções `Contrato vigente 2.7.6` de cada ficha, com descritores e offsets.

### Segunda leitura e limites

- Releitura crítica própria comparou `contract.txt`, `metadata.txt`, `methods.txt` e `behavior.txt` com as 11 fichas: não há divergência material entre os valores source-pinned históricos e o bytecode para tier/mana/escola/augments/limites. As fórmulas numéricas permanecem separadas de config efetiva.
- Nenhum valor de `NOT_VERIFIED`/`NOT_TESTED` foi promovido. Config instalada, manifests, recipes implantadas, entidades executoras, claims/protection, networking, performance e QA físico permanecem `NÃO VERIFICADO`. Universo integral do provider não fechado.
- Autoridade: Ars Nouveau conserva mana, Source, gramática e contexto; Create conserva processamento; Ars Technica é a ponte concreta; Black Arcana mantém `NO_MUTATION`/fail-closed. Nenhum hook, adapter, runtime ou perk é homologado por esta auditoria.
