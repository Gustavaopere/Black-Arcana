# Ars Elemancy 1.18.3 — evidência estática do JAR instalado

Status: `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY / NO_MUTATION / RUNTIME QA NOT TESTED`

Este documento é evidência documental própria, produzida por inspeção read-only. Não copia código nem assets do provider. Ele complementa — não substitui — a [matriz causal](PERK-CAUSAL-EQUIPMENT-MATRIX-1.18.3.md) e o [checkpoint histórico](../../meta/PHASE2T-ARS-ELEMANCY-CHECKPOINT.md), que permanecem como descrição source-pinned.

## 1. Identidade do artefato

- Artefato físico autorizado: `ars_elemancy-1.21.1-1.18.3.jar` (diretório lido de `MODS_PATH.txt`; nada foi modificado).
- SHA-1: `f7e01437c86fc74e2abb2ad93554dc20c30b214b`.
- SHA-256: `502366f85dfde7bf13ceef571cc3c2ba9c7960d35fa54d5e2cdf6e8f407fc9cf`.
- Tamanho: `792.016` bytes.
- Mod ID: `ars_elemancy`; versão `1.18.3` (`${file.jarVersion}` no manifesto); Minecraft/loader: `1.21.1` / NeoForge.
- `META-INF/neoforge.mods.toml` lido diretamente do ZIP declara `modId="ars_elemancy"`, `displayName="Ars Elemancy"` e `license="GNU Lesser General Public License v3.0"`. A divergência de licença em relação ao `LICENSE` GPLv3 do source fixado já está registrada em [PROVENANCE-DELTA-PHASE2T-ARS-ELEMANCY.md](../../meta/PROVENANCE-DELTA-PHASE2T-ARS-ELEMANCY.md) e não foi resolvida por escolha silenciosa.
- Source pin: `Lyrellion/Ars-Elemancy@dfb18286106aca1ca39a9b0053d64a1ef5041751`, release-aligned com `1.18.3`. Hosts físicos declarados no check-point: Ars Nouveau `5.13.1`, Ars Elemental `0.7.10.1`, Sauce/Curios; ABI/runtime efetivo permanece **NÃO VERIFICADO**.
- O JAR contém 67 classes sob `lyrellion/ars_elemancy/`; 683 entradas ZIP no total.

Comandos reproduzíveis (substituir `<JAR>` pelo caminho autorizado):

```powershell
Get-FileHash <JAR> -Algorithm SHA1
Get-FileHash <JAR> -Algorithm SHA256
(Get-Item <JAR>).Length
jar tf <JAR> | Select-String 'lyrellion/ars_elemancy/.*\.class$'
javap -classpath <JAR> -p -c <classe.fully.qualified>
javap -classpath <JAR> -p -v <classe.fully.qualified>
```

Os offsets abaixo são de `javap -p -c`, não source lines; onde aparência de string é construída por concatenação, `javap -v` foi usado para ler as constantes de `BootstrapMethods`. Os dumps ficaram apenas em `scratch/` e não são versionados.

## 2. Classes presentes no JAR e achados por família

### 2.1 Camada comum às sete famílias

| Elemento | Classe / método | Achado material com offset `javap` |
|---|---|---|
| Escolas | `ModRegistry` static | `tempest` 115-132 = Air+Water; `cinder` 138-156 = Air+Fire; `silt` 162-180 = Air+Earth; `mire` 187-205 = Earth+Water; `vapor` 211-229 = Fire+Water; `lava` 236-255 = Fire+Earth; cada uma via `SpellSchool.withSubSchool`. `elemancer` usa `SpellSchools.ELEMENTAL` diretamente em `ModItems` 561 e 666. |
| IDs de registry | `ModItems` | Sete foci em 338-368, sete essências em 415-445 e sete bangles em 450-480, todos com prefixo `ars_elemancy:`. `ArmorSet$Light/$Medium/$Heavy` registram 12 armaduras por família; `javap -v` confirma os sufixos `_hood/_tunic/_pants/_shoes`, `_hat/_robes/_leggings/_boots` e `_helmet/_chestplate/_leggings_heavy/_boots_heavy`. Total documentado: 105 itens (7+7+7+84), 0 glyphs e 0 perks próprios. |
| Foco — amplificação | `ElemancyFocus.applyItemModifiers` | `element.isPartOfSchool(spellPart)` em 25; `getBoostMultiplier()` em 13/29; `ldc2_w 2.0d` em 30; `SpellStats.Builder.addAmplification` em 32. A adição é condicional ao filtro de escola; não é +200% de dano automaticamente. |
| Foco — buff por escola | `ElemancyFocus.getBoostMultiplier` | `lookupswitch` de sete nomes em 49-110 e `tableswitch` 0..6 em 113-128, retornando `Tempest/Silt/Vapor/Mire/Lava/Cinder/ElementalMasteryBuff`. Defaults `1.0` em `ConfigHandler$Common` 75, 89, 103, 117, 131, 145 e 159. |
| Foco — desconto | `ElemancyFocus.getDiscount` | Lê `MajorFocusDiscount` em 13-15; default `0.25`, intervalo `[0,0.99]` em `ConfigHandler$Common` 39-43. `ElemancyArmor.getManaDiscount` chama `getDiscount(List)` em 30 e `Mth.ceil` em 31. |
| Foco — tick ambiental | `ElemancyFocus.curioTick` | Guarda `level.isClientSide` em 7-10, exige `Player` em 21-24, exige `regen_bonus` (default `true`, `ConfigHandler$Common` 45-52) em 33-48 e executa quando `tickCount % 20 == 0` em 53-59. |
| Foco — efeitos ambientais | `ElemancyFocus.applyEnvironmentalEffects` | Fire 144-177: `isOnFire`/`isInLava` → `SPELL_DAMAGE_EFFECT` 200 ticks, amp 1. Water 180-319: `isInWaterRainOrBubble`; nadando → `DOLPHINS_GRACE` 200/1 e `MANA_REGEN` 120/1; sem nadar → `MANA_REGEN` 120/0. Air 255-357: com `SHOCKED_EFFECT` → `MANA_REGEN` 60/1 + `SPELL_DAMAGE` 60/1; sem SHOCKED e `Y>200.0d` → `MANA_REGEN` 120/0. Earth 336-371: `Y<0.0d` → `MANA_REGEN` 120/0. Recursão nas subescolas em 372-387. |
| Foco — Earth | `ElemancyFocus.getAttributeModifiers` | Para `ELEMENTAL_EARTH` em 411-412, `KNOCKBACK_RESISTANCE` `+0.2` `ADD_VALUE` em 415-422. |
| Bangle | `ElemancyBangle.getAttributeModifiers` | Copia `school.getSubSchools()` em 31-34; `tableswitch` 0..5 em 110-124. Air 260-309: `MOVEMENT_SPEED +0.06` e `ATTACK_KNOCKBACK +1.2`. Anima 313-337: `MAX_HEALTH +4`. Earth 341-365: `KNOCKBACK_RESISTANCE +0.3`. Fire 369-440: `Biome.getBaseTemperature() > 1.8f` em 407-413 → `MOVEMENT_SPEED +0.035`. Summon 444-468: `SUMMON_POWER +2`. Water 472-538: `SWIM_SPEED +0.5` e, com `isInWaterOrRain`, `MOVEMENT_SPEED +0.035`. Todas as operações são `ADD_VALUE`. |
| Armadura — mana | `ElemancyArmor.getDefaultAttributeModifiers` | Delega ao `AnimatedMagicArmor` host em 633; acrescenta `PerkAttributes.MAX_MANA` com `ARMOR_MAX_MANA` em 634-653 e `MANA_REGEN_BONUS` com `ARMOR_MANA_REGEN` em 654-673, ambos `ADD_VALUE` por peça. Defaults: `100` (0..10000) em `ConfigHandler$Common` 187-195 e `4` (0..100) em 207-213. |
| Fraquezas | `ArmorSet` static | `weaknessMap` em 96-107: fire→water, water→air, air→earth, earth→fire. `resistanceMap` em 108-117 é o inverso. |

### 2.2 Ramo de armadura por família

| Ficha | Branch `ELEMENTAL` (elemancer) | Branch de subescolas (demais famílias) |
|---|---|---|
| `tempest.md` | Não se aplica: school própria Air+Water. | `LightArmorE` 130-353 / `MediumArmorE` 132-349 / `HeavyArmorE` 130-353: por subescola defesa `+12.5/+25/+50`, poder `+2/+1/+0.5`; fraqueza `-25/-12.5/+25` `ADD_VALUE`. O sinal positivo na heavy é o implementado no bytecode. |
| `cinder.md` | Não se aplica: school própria Air+Fire. | Mesmas constantes e offsets das classes compartilhadas; família distingue-se pelas subescolas Air+Fire e IDs `cinder_*`. |
| `silt.md` | Não se aplica: school própria Air+Earth. | Mesmas constantes; subescolas Air+Earth e IDs `silt_*`. |
| `mire.md` | Não se aplica: school própria Earth+Water. | Mesmas constantes; subescolas Earth+Water e IDs `mire_*`. |
| `vapor.md` | Não se aplica: school própria Fire+Water. | Mesmas constantes; subescolas Fire+Water e IDs `vapor_*`. |
| `lava.md` | Não se aplica: school própria Fire+Earth. | Mesmas constantes; subescolas Fire+Earth e IDs `lava_*`. |
| `elemancer.md` | `LightArmorE` 34-77 `12.5/2.0`; `MediumArmorE` 28-71 `25.0/1.0`; `HeavyArmorE` 34-77 `75.0/0.5`. O branch compara identidade com `SpellSchools.ELEMENTAL` e retorna antes do loop de subescolas. | Não aplicável: não percorre `weaknessMap` neste branch. |

## 3. Grau de evidência e limites

- Grau aplicado às sete fichas: `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`. O source revision fixa autoria e interpretação; SHA-1/SHA-256 fixa a identidade do artefato físico; o `javap` confirma que os pontos materiais listados estão presentes nos bytes do JAR instalado.
- Não se afirma equivalência byte-a-byte entre todo o source e todo o JAR, nem paridade de todos os métodos, recursos, networking, renderização ou GUI. Onde source e bytecode foram confrontados nos pontos acima, não houve divergência material.
- `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`.
- Configuração efetiva do pack, Ars Nouveau `5.13.1`, Ars Elemental `0.7.10.1`, Sauce/Curios, servidor dedicado, cliente e Survival permanecem pendentes. Ordem final de `AttributeModifier`, stacking de quatro peças, recomputação em equip/unequip e a árvore real de `SpellSchools.ELEMENTAL.getSubSchools()` são hipóteses de QA, não comportamento observado em execução.
- A divergência de licença entre `LICENSE` (GPLv3) e `neoforge.mods.toml` (LGPLv3) permanece documentada; nenhum código, asset ou texto proprietário foi copiado para este catálogo.
- O universo aqui é um **recorte observado** de sete famílias de equipamento. Os 105 itens já constavam do registry documentado e **não** são 105 novas magias: +0 glyphs, +0 feitiços e +0 perks próprios. Homologação de hooks, implementação de perks e QA física não são reivindicadas.

## 4. Inventário do recorte e denominador

As sete famílias certificadas têm os seguintes IDs de ficha no ledger:

1. `✅-ars-elemancy/equipment/cinder.md`
2. `✅-ars-elemancy/equipment/elemancer.md`
3. `✅-ars-elemancy/equipment/lava.md`
4. `✅-ars-elemancy/equipment/mire.md`
5. `✅-ars-elemancy/equipment/silt.md`
6. `✅-ars-elemancy/equipment/tempest.md`
7. `✅-ars-elemancy/equipment/vapor.md`

Denominador anterior na `main`: **7 fichas detectadas, 0 certificadas**. Novo: **7 fichas detectadas, 7 certificadas**. Nenhuma pasta, nome de arquivo ou regra de `is_card()` foi alterada; a mudança é exclusivamente de evidência e ledger. O provider **não** é declarado de universo fechado: trata-se do recorte observado de equipamentos, sem homologação de adapters nem QA física.
