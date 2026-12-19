# Gaze 1.1.7.1 — fechamento do universo Level 2

## Escopo e revisão

A lacuna material da main após o piloto histórico é a ausência dos 27 contratos estáticos e certificados Perk-Ready do provider Gaze. Este ciclo complementa o fechamento agregado, sem repetir a investigação válida. Base Black Arcana `3a97d69c7ab6589b9aef35419964cb497544f1be` (Farmers Spell merge); [modlist vigente fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md), linha física #085, versão 1.1.7.1. Dossiê da categoria Combat + Magic, registra SHA-1 físico histórico `a8cb3190bde157f78160ce65c202ce2d47fb2041`. JAR publicado Modrinth `od4ltbRo`, mesmo basename/versão. SHA-1 físico conferido em workflow isolado (`34676660467` GREEN); SHA-256 recalculado nesta sessão `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`. Igualdade física vs publisher e equivalência binária com source não demonstradas. Source commit upstream **pendente de verificação**; reaproveitada proveniência do workflow de auditoria binária.

## Universo comprovado do JAR físico exato

JAR `gaze-1.1.7.1.jar` inspecionado via `jar tf` + decompilação Vineflower + `javap -p -s -c` nas 27 classes de effect/spell + 5 classes de registry. O universo fecha **27 identidades provider-owned registradas estaticamente**:

| # | ID | Ficha individual | Categoria | Substrato |
|---|----|---|---|---|
| 1 | gaze:soulward_shield | [irons/soulward-shield.md](irons/soulward-shield.md) | Iron's Spell (Ender) | Iron's SpellRegistry |
| 2 | gaze:gaze_lesser_arcane_rite | [spirit-rites/arcane/gaze-lesser-arcane-rite.md](spirit-rites/arcane/gaze-lesser-arcane-rite.md) | Spirit Rite (Arcane/Lesser) | Malum DeferredRegister |
| 3 | gaze:gaze_greater_arcane_rite | [spirit-rites/arcane/gaze-greater-arcane-rite.md](spirit-rites/arcane/gaze-greater-arcane-rite.md) | Spirit Rite (Arcane/Greater) | Malum DeferredRegister |
| 4 | gaze:gaze_lesser_aerial_rite | [spirit-rites/aerial/gaze-lesser-aerial-rite.md](spirit-rites/aerial/gaze-lesser-aerial-rite.md) | Spirit Rite (Aerial/Lesser) | Malum DeferredRegister |
| 5 | gaze:corrupt_gaze_lesser_aerial_rite | [spirit-rites/aerial/gaze-lesser-aerial-corrupt-rite.md](spirit-rites/aerial/gaze-lesser-aerial-corrupt-rite.md) | Spirit Rite (Aerial/Lesser/Corrupt) | Malum DeferredRegister |
| 6 | gaze:gaze_greater_aerial_rite | [spirit-rites/aerial/gaze-greater-aerial-rite.md](spirit-rites/aerial/gaze-greater-aerial-rite.md) | Spirit Rite (Aerial/Greater) | Malum DeferredRegister |
| 7 | gaze:corrupt_gaze_greater_aerial_rite | [spirit-rites/aerial/gaze-greater-aerial-corrupt-rite.md](spirit-rites/aerial/gaze-greater-aerial-corrupt-rite.md) | Spirit Rite (Aerial/Greater/Corrupt) | Malum DeferredRegister |
| 8 | gaze:gaze_lesser_aqueous_rite | [spirit-rites/aqueous/gaze-lesser-aqueous-rite.md](spirit-rites/aqueous/gaze-lesser-aqueous-rite.md) | Spirit Rite (Aqueous/Lesser) | Malum DeferredRegister |
| 9 | gaze:corrupt_gaze_lesser_aqueous_rite | [spirit-rites/aqueous/gaze-lesser-aqueous-corrupt-rite.md](spirit-rites/aqueous/gaze-lesser-aqueous-corrupt-rite.md) | Spirit Rite (Aqueous/Lesser/Corrupt) | Malum DeferredRegister |
| 10 | gaze:gaze_greater_aqueous_rite | [spirit-rites/aqueous/gaze-greater-aqueous-rite.md](spirit-rites/aqueous/gaze-greater-aqueous-rite.md) | Spirit Rite (Aqueous/Greater) | Malum DeferredRegister |
| 11 | gaze:corrupt_gaze_greater_aqueous_rite | [spirit-rites/aqueous/gaze-greater-aqueous-corrupt-rite.md](spirit-rites/aqueous/gaze-greater-aqueous-corrupt-rite.md) | Spirit Rite (Aqueous/Greater/Corrupt) | Malum DeferredRegister |
| 12 | gaze:gaze_lesser_earthen_rite | [spirit-rites/earthen/gaze-lesser-earthen-rite.md](spirit-rites/earthen/gaze-lesser-earthen-rite.md) | Spirit Rite (Earthen/Lesser) | Malum DeferredRegister |
| 13 | gaze:corrupt_gaze_lesser_earthen_rite | [spirit-rites/earthen/gaze-lesser-earthen-corrupt-rite.md](spirit-rites/earthen/gaze-lesser-earthen-corrupt-rite.md) | Spirit Rite (Earthen/Lesser/Corrupt) | Malum DeferredRegister |
| 14 | gaze:gaze_greater_earthen_rite | [spirit-rites/earthen/gaze-greater-earthen-rite.md](spirit-rites/earthen/gaze-greater-earthen-rite.md) | Spirit Rite (Earthen/Greater) | Malum DeferredRegister |
| 15 | gaze:corrupt_gaze_greater_earthen_rite | [spirit-rites/earthen/gaze-greater-earthen-corrupt-rite.md](spirit-rites/earthen/gaze-greater-earthen-corrupt-rite.md) | Spirit Rite (Earthen/Greater/Corrupt) | Malum DeferredRegister |
| 16 | gaze:gaze_lesser_infernal_rite | [spirit-rites/infernal/gaze-lesser-infernal-rite.md](spirit-rites/infernal/gaze-lesser-infernal-rite.md) | Spirit Rite (Infernal/Lesser) | Malum DeferredRegister |
| 17 | gaze:corrupt_gaze_lesser_infernal_rite | [spirit-rites/infernal/gaze-lesser-infernal-corrupt-rite.md](spirit-rites/infernal/gaze-lesser-infernal-corrupt-rite.md) | Spirit Rite (Infernal/Lesser/Corrupt) | Malum DeferredRegister |
| 18 | gaze:gaze_greater_infernal_rite | [spirit-rites/infernal/gaze-greater-infernal-rite.md](spirit-rites/infernal/gaze-greater-infernal-rite.md) | Spirit Rite (Infernal/Greater) | Malum DeferredRegister |
| 19 | gaze:corrupt_gaze_greater_infernal_rite | [spirit-rites/infernal/gaze-greater-infernal-corrupt-rite.md](spirit-rites/infernal/gaze-greater-infernal-corrupt-rite.md) | Spirit Rite (Infernal/Greater/Corrupt) | Malum DeferredRegister |
| 20 | gaze:gaze_lesser_sacred_rite | [spirit-rites/sacred/gaze-lesser-sacred-rite.md](spirit-rites/sacred/gaze-lesser-sacred-rite.md) | Spirit Rite (Sacred/Lesser) | Malum DeferredRegister |
| 21 | gaze:corrupt_gaze_lesser_sacred_rite | [spirit-rites/sacred/gaze-lesser-sacred-corrupt-rite.md](spirit-rites/sacred/gaze-lesser-sacred-corrupt-rite.md) | Spirit Rite (Sacred/Lesser/Corrupt) | Malum DeferredRegister |
| 22 | gaze:gaze_greater_sacred_rite | [spirit-rites/sacred/gaze-greater-sacred-rite.md](spirit-rites/sacred/gaze-greater-sacred-rite.md) | Spirit Rite (Sacred/Greater) | Malum DeferredRegister |
| 23 | gaze:corrupt_gaze_greater_sacred_rite | [spirit-rites/sacred/gaze-greater-sacred-corrupt-rite.md](spirit-rites/sacred/gaze-greater-sacred-corrupt-rite.md) | Spirit Rite (Sacred/Greater/Corrupt) | Malum DeferredRegister |
| 24 | gaze:gaze_lesser_wicked_rite | [spirit-rites/wicked/gaze-lesser-wicked-rite.md](spirit-rites/wicked/gaze-lesser-wicked-rite.md) | Spirit Rite (Wicked/Lesser) | Malum DeferredRegister |
| 25 | gaze:corrupt_gaze_lesser_wicked_rite | [spirit-rites/wicked/gaze-lesser-wicked-corrupt-rite.md](spirit-rites/wicked/gaze-lesser-wicked-corrupt-rite.md) | Spirit Rite (Wicked/Lesser/Corrupt) | Malum DeferredRegister |
| 26 | gaze:gaze_greater_wicked_rite | [spirit-rites/wicked/gaze-greater-wicked-rite.md](spirit-rites/wicked/gaze-greater-wicked-rite.md) | Spirit Rite (Wicked/Greater) | Malum DeferredRegister |
| 27 | gaze:corrupt_gaze_greater_wicked_rite | [spirit-rites/wicked/gaze-greater-wicked-corrupt-rite.md](spirit-rites/wicked/gaze-greater-wicked-corrupt-rite.md) | Spirit Rite (Wicked/Greater/Corrupt) | Malum DeferredRegister |

São 27 objetos independentes de ação (1 Iron's spell + 26 Spirit Rites). Spirit costs, effect payloads, targeting, radius formulas e tags são componentes dos 27 objetos, não objetos adicionais. Não contar valores dinâmicos de Spirit/Geas, progressão do Malum, ou itens/rune do provider como conteúdo adicional. O denominador de contratos passa do recorte anterior (0/27) para **27/27**; o denominador de magias/rites da métrica semântica é 27.

## Gate de config crítico

`Config.DISABLE_GAZE_RITES` (COMMON boolean, default `false` no código) suprime o registro dos 26 Spirit Rites quando `true`. O valor **efetivamente implantado no modpack não foi verificado**. Consequência: os 26 Spirit Rites mantêm estado `CONDITIONAL` para ativação estrita; apenas o Iron's spell `gaze:soulward_shield` (gate `ModList.isLoaded("irons_spellbooks")`, satisfeito no pack físico) é `COUNTED_EXACT` incondicional.

## Reprodução read-only

```sh
# Verificar JAR físico
Get-FileHash -Algorithm SHA1 gaze-1.1.7.1.jar
Get-FileHash -Algorithm SHA256 gaze-1.1.7.1.jar

# Listar classes de spell/rite no JAR
jar tf gaze-1.1.7.1.jar | grep -E "class.*(Soulward|RiteEffect)" | sort

# Auditar spell Iron's
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell

# Auditar registry Iron's
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.IronsCompat

# Auditar registry Spirit Rites
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRiteRegistry

# Auditar qualquer Spirit Rite Effect (exemplo)
javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialRiteEffect

# Extrair e inspecionar JSONs dos Spirit Rites
jar xf gaze-1.1.7.1.jar data/gaze/malum/spirit_rites/
cat data/gaze/malum/spirit_rites/*.json

# Verificar GeasEffectType e Runes
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeGeasRegistry
javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.registry.GazeRuneRegistry
```

A árvore do JAR e o conteúdo das classes foram reconsultados localmente nesta sessão via JDK 21, Vineflower e javap; comandos acima são reprodução. Ver [evidência binária](EVIDENCE-AND-PROVENANCE.md) e [auditoria técnica](TECHNICAL-AUDIT.md). Grau aceito pelas regras do catálogo: `EXACT_HASH_MATCHED_ARTIFACT_STRUCTURAL_REGISTRY_AUDIT_CLOSED`. Fechamento estático do universo binary-matched, sem promoção de hooks, runtime, QA, config deployed, composição de progressão do host ou paridade de source com JAR. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED` preservados.

## Continuidade

Branch `catalog/opencode-gaze-1.1.7.1`. 27 contratos estáticos binary-matched + 8 artefatos de nível provider publicados em um lote; 0/27 certificados na base main, 27/27 candidatos nesta branch. Próximo passo: gates do PR sobre HEAD efetivo e reconciliação com main antes de merge. Não declarar integrado antes de confirmação. Mover `C:\Users\gusta\Desktop\Black Arcana\PROVIDERS\085-gaze.md` para `PROVIDERS\JÁ FOI\` após merge confirmado.