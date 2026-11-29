# Apprentice's Codex 1.0.1.1 — Eldritch

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Eldritch observado no `SpellRegistry.java` do artefato: **9/9** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider. O texto legado anterior foi substituído; `moon_light` já possuía a ficha certificada `moonlight.md` e não entra novamente na contagem.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:deep_sensor` | [Deep Sensor](deep-sensor.md) | 3 | LEGENDARY | 100.0 | INSTANT | `100 + 50*(n-1)` | `60 + 20*(n-1)` |
| `apprenticecodex:echo_arrow` | [Echo Arrow](echo-arrow.md) | 4 | LEGENDARY | 8.0 | LONG | `1500 + 500*(n-1)` | `120 + 30*(n-1)` |
| `apprenticecodex:echo_cast` | [Echo Cast](echo-cast.md) | 1 | LEGENDARY | 0.0 | LONG | `0 + 0*(n-1)` | `50 + 0*(n-1)` |
| `apprenticecodex:mana_transcription` | [Mana Transcription](mana-transcription.md) | 1 | LEGENDARY | 4.0 | LONG | `0 + 0*(n-1)` | `500 + 0*(n-1)` |
| `apprenticecodex:moon_light` | [Moonlight](moonlight.md) | 3 | LEGENDARY | 8.0 | LONG | `1200 + 900*(n-1)` | `120 + 30*(n-1)` |
| `apprenticecodex:otherworld_lens` | [Otherworld Lens](otherworld-lens.md) | 1 | LEGENDARY | 5.0 | CONTINUOUS | `0 + 0*(n-1)` | `35 + 0*(n-1)` |
| `apprenticecodex:palette_shift` | [Palette Shift](palette-shift.md) | 1 | LEGENDARY | 30.0 | INSTANT | `0 + 0*(n-1)` | `50 + 0*(n-1)` |
| `apprenticecodex:soul_conversion` | [Soul Conversion](soul-conversion.md) | 1 | LEGENDARY | 30.0 | LONG | `0 + 0*(n-1)` | `500 + 0*(n-1)` |
| `apprenticecodex:spectral_wing` | [Spectral Wing](spectral-wing.md) | 1 | LEGENDARY | 2.0 | INSTANT | `0 + 0*(n-1)` | `150 + 0*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. Chaves de dano relacionadas neste lote: `ECHO_ARROW`; `SACRED_ARROW` pertence à família Holy, não a esta; quando declaradas, `DamageMultiplierKey` tem default `1.0` e faixa `[0.1,10.0]`, sem leitura da configuração instalada.

## Resumo das raízes

- **Palette Shift** — Pastel Staff-only attunement marker for the next spell.
- **Moonlight** — uninterruptible spatial flash-cut that also attacks magical effects/casting.
- **Deep Sensor** — vibration sensing through walls with movement-vibration suppression.
- **Spectral Wing** — launch into glide, then recast for directional boost.
- **Echo Cast** — Multicast Echo Staff-only next-spell multicast amplifier.
- **Otherworld Lens** — server-validated temporary lens/viewing session on a block surface.
- **Mana Transcription** — high-cost enchantment extraction / prior-anvil-work reset workflow using held items and XP.
- **Echo Arrow** — flecha inicial que eclode seguimentos curtos com dano constante.
- **Soul Conversion** — recarga completa da staff do Malum, condicionada ao mod opcional e ao transdutor.

Componentes como entidades, projéteis, orbes, cast data, runtimes, pacotes, efeitos, tipos de dano e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
