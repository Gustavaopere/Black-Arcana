# Dreamless Spells 1.1.9 — contratos técnicos estáticos de nível 2 (4 spells + overlay Counterspell)

**Escopo:** cinco fichas `COUNTED_EXACT` observadas neste provider lidas do JAR físico SHA-exato: `dreamless_spells:drained`, `dreamless_spells:dullard`, `dreamless_spells:doorway_effect` (classe `MuteSpell`), `dreamless_spells:jadeskin` e o overlay `CounterspellSpellMixin`. **+0 novas identidades:** os quatro IDs de spell já estavam fixados em [EXACT-BINARY-SPELLS-1.1.9.md](EXACT-BINARY-SPELLS-1.1.9.md); o overlay é comportamento sobre uma spell nativa do Iron's, não uma quinta spell registrada pelo Dreamless. Efeitos `mob_effect`, atributos, sons e o consumidor `ServerEvents` são liquidação das **mesmas raízes**. Números abaixo são operandos literais de bytecode, não valores medidos em jogo.

Este dossiê substitui, para fins de certificação de contrato estático, o estado anterior `EXACT_BINARY_METHOD_REFERENCES / SOURCE_ALIGNED_NUMBERS_NOT_BINARY_PROVEN` registrado em 27/10/2026: os corpos de método foram agora lidos com `javap -p -c -s`, e as fórmulas, gates, operandos e divergências antes apenas source-pinned estão comprovados no mesmo artefato.

## Artefato e reprodutibilidade

- Artefato: `dreamless_spells-1.1.9.jar`, **443.506 bytes**.
- SHA-1 `d51960bfb8af1aafa5d716ef9a48c3135f36b956`; SHA-256 `0bba022b47c2a2c1fda896fb3c68e34f23364ef987970e0a29c87eb3b8162f47`.
- `META-INF/neoforge.mods.toml`: `modId="dreamless_spells"`, `version="1.1.9"`, `authors="Iceforkkk"`, `loaderVersion="[4,)"`, `versionRange` NeoForge `[21.1.0,)`, Minecraft `[1.21.1, 1.22)`, `[[mixins]] config="dreamless.mixins.json"`. CurseForge project/file `1250250/7905334`; modlist física sibling #225. Sem substituição de versão.
- JDK 21.0.12 (`C:\Program Files\Java\jdk-21.0.12`). Despejos integrais ficam apenas em `scratch/dreamless-119-evidence/javap/` e `scratch/dreamless-119-evidence/javap-verify/`; nenhum JAR, classe ou asset é versionado. O JAR de instalação permanece intacto e somente leitura.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\dreamless_spells-1.1.9.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.empty.DrainedSpell
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.empty.DullardSpell
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.empty.MuteSpell
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.spells.ice.JadeskinSpell
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.effect.DSSEffects
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.effect.MuteEfftect
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.events.ServerEvents
javap -classpath $jar -p -v net.Iceforkkk.DreamlessAditions.events.ServerEvents
javap -classpath $jar -p -v net.Iceforkkk.DreamlessAditions.mixin.CounterspellSpellMixin
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.registries.DSSSchoolRegistry
javap -classpath $jar -p -c -s 'net.Iceforkkk.DreamlessAditions.spells.DSSSpells$Schools'
javap -classpath $jar -p -c -s net.Iceforkkk.DreamlessAditions.Dreamless_Spells
```

## Cadeia de registro e efeitos comuns (+0 raízes)

`DSSEffects.static {}` registra, nesta ordem, os holders `jadeskin`, `drained`, `emptied`, `dullard`, `mute` em `DeferredRegister<MobEffect>` do namespace `dreamless_spells` (offsets 0–91). Cada efeito é `JadeskinEffect`, exceto `mute`, que é `MuteEfftect` (nome da classe no JAR, HARMFUL, cor `3755355`, sem modifiers).

| Efeito | Categoria | Cor | Modificadores literais do bytecode |
|---|---|---:|---|
| `jadeskin` | BENEFICIAL | `16496449` | `Attributes.ATTACK_DAMAGE` `+0.5d ADD_MULTIPLIED_BASE`; `AttributeRegistry.ICE_SPELL_POWER` `+0.11999999731779099d ADD_MULTIPLIED_BASE`; `Attributes.ATTACK_SPEED` `+1.0d ADD_VALUE` (`lambda$static$0`, offsets 12–64) |
| `drained` | HARMFUL | `16496449` | `AttributeRegistry.MAX_MANA` `-0.10000000149011612d ADD_MULTIPLIED_TOTAL` (`lambda$static$1`, offsets 12–28) |
| `emptied` | NEUTRAL | `16496449` | `SPELL_RESIST` `+0.25d`, `EMPTY_SPELL_POWER` `+0.05000000074505806d`, `MAX_MANA` `-0.25d`, todos `ADD_MULTIPLIED_BASE` (`lambda$static$2`, offsets 12–66) |
| `dullard` | HARMFUL | `16496449` | `AttributeRegistry.SPELL_POWER` `-0.10000000149011612d ADD_MULTIPLIED_TOTAL` (`lambda$static$3`, offsets 12–28) |
| `mute` | HARMFUL | `3755355` | nenhum (`MuteEfftect.<init>` offsets 1–8) |

`ServerEvents` está **ativo**: a classe carrega `@net.neoforged.fml.common.EventBusSubscriber` e o método `onPlayerCastEvent` carrega `@net.neoforged.bus.api.SubscribeEvent` (`javap -v`). O corpo confirma: lê `SpellPreCastEvent.getEntity()` e `getSpellId()`, exige `ServerPlayer` e `!level.isClientSide()`, exige `player.hasEffect(MUTE_EFFECT)`, chama `setCanceled(true)`, envia action bar `display.dreamless_spells.doorway_effect_spell_forgotten` com cor `15949663` e toca `SoundEvents.FIRE_EXTINGUISH` em `SoundSource.PLAYERS` volume `0.5f` / pitch `1.0f` (offsets 0–137). O `getDuration()` lido no offset 62 não é consumido pelo handler. Varredura dos classfiles do JAR encontrou a string `ServerEvents` apenas em `net/Iceforkkk/DreamlessAditions/events/ServerEvents.class`; a ativação é por anotação, não por chamada cross-class.

O entrypoint `Dreamless_Spells.<init>` registra explicitamente `DSSEffects`, `DSSEntityRegistry`, `SpellRegistries`, `DSSAttributeRegistry` e `DSSSchoolRegistry` (offsets 63–80). Não há chamada a `DSSSpells$Schools.SCHOOLS.register(...)` no entrypoint.

## Contratos por ficha

### `dreamless_spells:drained` — [drained.md](empty/drained.md)

- **Construtor/config:** `ResourceLocation("dreamless_spells","drained")` (offsets 4–12); `DefaultConfig` `LEGENDARY`, escola `DSSSchoolRegistry.EMPTY_RESOURCE`, `maxLevel=3`, `cooldownSeconds=180.0` (offsets 15–45); `manaCostPerLevel=0`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=30`, `baseManaCost=0` (offsets 51–74).
- **Gate:** `checkPreCastConditions` exige `DSSEffects.EMPTIED_EFFECT` (offsets 0–7); sem ele, envia action bar `ui.dreamless_spells.unforsaken_status` em vermelho ao `ServerPlayer` e retorna false (offsets 10–63). Com o efeito, `preCastTargetHelper(..., 32, 0.35f)` e magnitude visual `3.0f` (offsets 64–81); drena o alvo via `TargetedTargetAreaCastData` e cria `TargetedAreaEntity` com cor de `MobEffectRegistry.SLOWED` (offsets 105–184).
- **Settlement:** `onCast` revalida `EMPTIED_EFFECT` (offsets 0–7) e, se o caster é `ServerPlayer`, envia `ui.dreamless_spells.forsaken_status` em roxo (offsets 10–59). Busca `LivingEntity` com `getBoundingBox().inflate(2.0d)` (offsets 133–151) e aplica, por `lambda$onCast$0`, `DRAINED_EFFECT` com duração `(int)(getSpellPower(level, entity) * 40.0f)`, amplifier `level-1`, `ambient=false`, `visible=false`, `showIcon=true` (offsets 36–66). Filtros: `AtomicInteger.get() < 5`, entidade diferente do caster, `distanceToSqr(caster) < 4.0d` (razo quadrado 4 ⇒ raio 2), `!DamageSources.isFriendlyFireBetween(caster, alvo)` (offsets 0–33).
- **Divergência comprovada:** o `AtomicInteger` é criado em `0` (offsets 104–109) e **nunca é incrementado** em `lambda$onCast$0`; o teste `>=5` nunca dispara. O cap de cinco vítimas declarado em `MAX_TARGETS=5` não é imposto pelo bytecode. Raio visual `3.0f` vs. busca `inflate(2.0d)` e `distanceToSqr < 4.0d` também é comprovado.

### `dreamless_spells:dullard` — [dullard.md](empty/dullard.md)

- **Construtor/config:** `dreamless_spells:dullard`, `LEGENDARY`, escola `DSSSchoolRegistry.EMPTY_RESOURCE`, `maxLevel=3`, `cooldownSeconds=180.0`, `manaCostPerLevel=0`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=30`, `baseManaCost=0` (offsets 4–74).
- **Gate:** idêntico ao de Drained — `EMPTIED_EFFECT`, `preCastTargetHelper(...,32,0.35f)`, magnitude `3.0f`, `TargetedTargetAreaCastData` (offsets 0–184).
- **Settlement:** `onCast` revalida `EMPTIED_EFFECT`, resolve o alvo de `TargetEntityCastData` e aplica `DULLARD_EFFECT` via `new MobEffectInstance(holder, getDuration(level,caster), getAmplifier(level,caster))` (offsets 100–127), seguido de `AbstractSpell.onCast` (offsets 128–136).
- **Fórmulas literais:** `getDuration = (int)((double)getSpellPower(level,entity) * 0.1d)` (offsets 0–12) e `getAmplifier = 1` fixo (offsets 0–1). `getUniqueInfo` mostra `getSpellPower * 10.0f` (offset 14). A divergência documentada é confirmada em bytecode: tooltip 2,5/5/7,5 s vs. settlement 0/1/1 ticks para poder neutro 5/10/15, com amplifier 1 em todos os níveis.

### `dreamless_spells:doorway_effect` (`MuteSpell`) — [mute-doorway-effect.md](empty/mute-doorway-effect.md)

- **Construtor/config:** `ResourceLocation("dreamless_spells","doorway_effect")` (offsets 4–12), `LEGENDARY`, escola `DSSSchoolRegistry.EMPTY_RESOURCE`, `maxLevel=5`, `cooldownSeconds=10.0`, `manaCostPerLevel=0`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=60`, `baseManaCost=0` (offsets 15–74).
- **Gate:** idêntico ao de Drained/Dullard, incluindo `EMPTIED_EFFECT` e magnitude visual `3.0f` (offsets 0–184).
- **Settlement:** aplica `MUTE_EFFECT` ao alvo com `getDuration`/`getAmplifier` e encadeia `AbstractSpell.onCast` (offsets 100–136).
- **Fórmulas literais:** `getDuration = (int)(power * 0.1d)`, `getAmplifier = 1` fixo; tooltip usa `power * 5.0f`. Divergência 0/1/1/2/2 ticks vs. 1,25/2,5/3,75/5/6,25 s confirmada em bytecode.
- **Consumidor:** `ServerEvents.onPlayerCastEvent` cancela o cast de qualquer escola enquanto `MUTE_EFFECT` estiver ativo, restrito a `ServerPlayer` em lado servidor (ver seção comum). Este é o único hook de cancelamento do provider; não há segundo cancelamento no JAR.

### `dreamless_spells:jadeskin` — [jadeskin.md](ice/jadeskin.md)

- **Construtor/config:** `dreamless_spells:jadeskin`, `LEGENDARY`, escola `SchoolRegistry.ICE_RESOURCE` (não Empty), `maxLevel=3`, `cooldownSeconds=60.0`, `manaCostPerLevel=80`, `baseSpellPower=5`, `spellPowerPerLevel=5`, `castTime=0` (INSTANT), `baseManaCost=150` (offsets 4–76). Mana neutra 150/230/310 confirmada por `baseManaCost + manaCostPerLevel*(level-1)`.
- **Settlement:** `onCast` aplica `JADESKIN_EFFECT` ao próprio caster (`aload_3` em offset 10) com duração `(int)(getSpellPower * 40.0f)`, amplifier `level-1`, `ambient=false`, `visible=false`, `showIcon=true` (offsets 1–27) e encadeia `AbstractSpell.onCast` (offsets 31–39). Não há gate `EMPTIED_EFFECT`.
- **Modifiers:** os três literais de `DSSEffects.lambda$static$0`, reproduzidos na tabela comum, confirmam Attack Damage `+0.5`, Ice Spell Power `+0.12` e Attack Speed `+1.0 ADD_VALUE`. Escalonamento nominal por amplifier é inferência do modelo padrão de `MobEffect`, não medição em servidor.

### Overlay `CounterspellSpellMixin` — [counterspell-empty-school.md](overlays/counterspell-empty-school.md)

- `dreamless.mixins.json` é `required=true`, `compatibilityLevel=JAVA_21`, `mixins=["CounterspellSpellMixin"]`, `injectors.defaultRequire=1`; `neoforge.mods.toml` declara o config em `[[mixins]]`.
- `CounterspellSpellMixin.getSchoolType()` retorna `DSSSpells$Schools.EMPTY.get()` (offsets 0–11), sem `@Inject`: é override direto da classe alvo `io.redspace.ironsspellbooks.spells.ender.CounterspellSpell`.
- `DSSSpells$Schools.static {}` cria `SCHOOLS` (`DeferredRegister<SchoolType>`), `EMPTY_RESOURCE = dreamless_spells:empty` e um `SchoolType` com cor `10729215`, tag `DSSTags.EMPTY_FOCUS`, atributos `EMPTY_SPELL_POWER`/`EMPTY_SPELL_RESIST`, som `dev.shadowsoffire.apothic_attributes...ALObjects$Sounds.DODGE` e damage type `DSSDamageTypes.EMPTY_MAGIC` (offsets 0–57). Não há `SCHOOLS.register(eventBus)` nessa classe.
- `DSSSchoolRegistry.static {}` cria `DSS_SCHOOLS`, o mesmo `dreamless_spells:empty`, `SchoolType` com cor `141414` via `Style.withColor`, som `SoundRegistry.EVOCATION_CAST` e os mesmos atributos/damage type (offsets 0–63); `DSSSchoolRegistry.register(IEventBus)` chama `DSS_SCHOOLS.register` (offsets 0–4) e é chamado pelo entrypoint no offset 80.
- **Conclusão estrita:** dois `SchoolType` distintos com o mesmo ID conceitual, um registrado e outro apenas referenciado pelo mixin. A divergência é provada em bytecode; **crash, holder unbound, classpath efetivo e resultado de `getSchoolType()` em runtime não são provados**. O overlay permanece `⛔ fail-closed` e não é uma quinta spell do provider.

## Fronteira do contrato

- **Provado:** identidade SHA-exata do JAR e dos metadados; config de quatro spells; gates `EMPTIED_EFFECT` e mensagens de action bar; fórmulas de duração/amplifier; custos (`castTime`, mana, cooldown); aplicação de efeitos e modifiers literais; seleção em área e filtros de Drained; ausência de incremento do cap; consumidor `SpellPreCastEvent` com anotações ativas; duas declarações/registros de escola Empty e qual delas o entrypoint registra.
- **Não provado:** config efetiva carregada no modpack, aceitação de dano/efeito em servidor, duração observada, física de spawn/targeting, multiplayer/networking, nome exibido, ordem de inicialização dos holders, holder unbound/crash do mixin, interoperabilidade com outros mods e qualquer hook mutador. `Emptied`, Empty Rune, crafting/loot e Survival permanecem fora desta afirmação.
- **Autoridade:** Dreamless/Iron's são autoridade sobre `SpellRegistry`, `DSSEffects`, `DSSSchoolRegistry`, schools, atributos, `SpellPreCastEvent` e `CounterspellSpell`. Black Arcana não duplica efeito, cancelamento, escola, custo, cooldown ou settlement; não registra terceira school Empty e não mixina Counterspell novamente.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum registro novo, certificação de perk, custo adicional, código Java, Stage ou alteração de config/CI.
