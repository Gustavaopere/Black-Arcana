# Apprentice's Codex 1.0.1.1 — Ender

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Ender observado no `SpellRegistry.java` do artefato: **17/17** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider. O texto legado anterior foi substituído; nenhum valor foi reaproveitado sem confirmação na ficha SHA-exata.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:anchor_blink` | [Anchor Blink](anchor-blink.md) | 1 | EPIC | 30.0 | LONG | `400 + 200*(n-1)` | `80 + 0*(n-1)` |
| `apprenticecodex:arcane_beam` | [Arcane Beam](arcane-beam.md) | 5 | RARE | 12.0 | CONTINUOUS | `200 + 100*(n-1)` | `5 + 5*(n-1)` |
| `apprenticecodex:arcane_blast` | [Arcane Blast](arcane-blast.md) | 10 | COMMON | 1.0 | LONG | `40 + 5*(n-1)` | `20 + 4*(n-1)` |
| `apprenticecodex:assist_wings` | [Assist Wings](assist-wings.md) | 3 | RARE | 0.0 | INSTANT | `100 + 100*(n-1)` | `20 + 0*(n-1)` |
| `apprenticecodex:auto_magnet` | [Auto Magnet](auto-magnet.md) | 5 | COMMON | 0.0 | INSTANT | `100 + 25*(n-1)` | `40 + 10*(n-1)` |
| `apprenticecodex:demicreator_wings` | [Demi-creator Wings](demicreator-wings.md) | 3 | EPIC | 90.0 | LONG | `800 + 250*(n-1)` | `300 + 100*(n-1)` |
| `apprenticecodex:long_stride` | [Long Stride](long-stride.md) | 1 | RARE | 12.0 | CONTINUOUS | `0 + 0*(n-1)` | `12 - 1*(n-1)` |
| `apprenticecodex:mana_slash` | [Mana Slash](mana-slash.md) | 1 | RARE | 0.0 | INSTANT | `50 + 25*(n-1)` | `30 + 0*(n-1)` |
| `apprenticecodex:manifestation_grimoire` | [Manifestation Grimoire](manifestation-grimoire.md) | 1 | LEGENDARY | 60.0 | LONG | `0 + 0*(n-1)` | `100 + 0*(n-1)` |
| `apprenticecodex:mantis_leap` | [Mantis Leap](mantis-leap.md) | 3 | RARE | 8.0 | LONG | `1200 + 400*(n-1)` | `70 + 15*(n-1)` |
| `apprenticecodex:mirage_avoidance` | [Mirage Avoidance](mirage-avoidance.md) | 1 | EPIC | 3.0 | INSTANT | `0 + 0*(n-1)` | `50 + 0*(n-1)` |
| `apprenticecodex:personal_shelf` | [Personal Shelf](personal-shelf.md) | 1 | RARE | 5.0 | LONG | `0 + 0*(n-1)` | `50 + 0*(n-1)` |
| `apprenticecodex:quick_blink` | [Quick Blink](quick-blink.md) | 3 | EPIC | 12.0 | INSTANT | `0 + 0*(n-1)` | `100 + 0*(n-1)` |
| `apprenticecodex:remote_eye` | [Remote Eye](remote-eye.md) | 3 | EPIC | 30.0 | INSTANT | `100 + 30*(n-1)` | `80 + 25*(n-1)` |
| `apprenticecodex:rift_hole` | [Rift Hole](rift-hole.md) | 3 | EPIC | 10.0 | INSTANT | `100 + 25*(n-1)` | `150 + 50*(n-1)` |
| `apprenticecodex:servant_gaze` | [Servant Gaze](servant-gaze.md) | 5 | UNCOMMON | 150.0 | LONG | `500 + 200*(n-1)` | `75 + 0*(n-1)` |
| `apprenticecodex:wavering_star` | [Wavering Star](wavering-star.md) | 1 | LEGENDARY | 1.0 | INSTANT | `0 + 0*(n-1)` | `50 + 0*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. Chaves de dano relacionadas neste lote: nenhuma chave de dano consumida pelas duas raízes deste lote; quando declaradas, `DamageMultiplierKey` tem default `1.0` e faixa `[0.1,10.0]`, sem leitura da configuração instalada.

## Resumo das raízes

- **Arcane Blast** — direct arcane hit + Arcane Charge.
- **Arcane Beam** — continuous 32-block piercing beam consuming Arcane Charge at completion.
- **Personal Shelf** — temporary personal storage/block interface.
- **Assist Wings** — bounded jump/air-mobility utility.
- **Manifestation Grimoire** — item-only legendary grimoire manifestation.
- **Mantis Leap** — uninterruptible leap + summoned blade slash.
- **Auto Magnet** — toggled item/XP collection familiar.
- **Remote Eye** — server-owned remote-view state.
- **Mana Slash** — item-tied weapon-damage-scaled mana slash.
- **Long Stride** — item-only sustained mobility channel.
- **Rift Hole** — bounded temporary tunnel that restores original blocks.
- **Demi-creator Wings** — bounded-area temporary creative flight.
- **Mirage Avoidance** — 25-tick evasive movement state with 15-tick invulnerability.
- **Anchor Blink** — item-tied dagger anchor/teleport setup.
- **Servant Gaze** — long-lived owner-bound autonomous staff turret.
- **Quick Blink** — teleporte curto recastável com exclusão mútua em relação ao blink do manto.
- **Wavering Star** — alternância instantânea do modo de voo do manto, sem projétil ou dano.

Componentes como entidades, projéteis, orbes, cast data, runtimes, pacotes, efeitos, tipos de dano e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
