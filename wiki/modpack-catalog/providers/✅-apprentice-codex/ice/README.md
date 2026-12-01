# Apprentice's Codex 1.0.1.1 — Ice

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Ice observado no `SpellRegistry.java` do artefato: **4/4** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:frost_rune` | Frost Rune | 5 | Uncommon | 8.0 s | Long | `1200 + 200*(n-1)` | `50 + 10*(n-1)` |
| `apprenticecodex:inscribe_ice` | Inscribe Ice | 5 | Uncommon | 2.0 s | Instant | `100 + 30*(n-1)` | `30 + 15*(n-1)` |
| `apprenticecodex:totem_of_permafrost` | Totem of Permafrost | 5 | Uncommon | 12.0 s | Instant | `200 + 150*(n-1)` | `30 + 15*(n-1)` |
| `apprenticecodex:lunar_aim` | [Lunar Aim](lunar-aim.md) | 5 | EPIC | 8.0 | LONG | `400 + 100*(n-1)` | `60 + 15*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. As chaves `FROST_RUNE`, `INSCRIBE_ICE`, `TOTEM_OF_PERMAFROST` e `LUNAR_AIM` de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]`; os valores instalados não foram lidos.

## Resumo das raízes

- **Frost Rune** — rune terrestre com armamento, gatilho por proximidade, blast frio, Slowness e `FrostTrapped`.
- **Inscribe Ice** — leque de daggers com `NotchedFrozen`, burst no terceiro acerto e cadeia limitada a 50%.
- **Totem of Permafrost** — totem temporário recastável com pulsos de dano, congelamento incremental e Slowness.
- **Lunar Aim** — quatro setas em leque com homing tardio e burst transitório.

Componentes como blocos, block entities, jobs, projéteis, efeitos, tipos de dano, entidades, pacotes de cliente e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
