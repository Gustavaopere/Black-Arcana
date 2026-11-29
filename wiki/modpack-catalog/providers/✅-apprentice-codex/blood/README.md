# Apprentice's Codex 1.0.1.1 — Blood

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Blood observado no `SpellRegistry.java` do artefato: **4/4** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider. O texto legado anterior foi substituído; nenhum valor foi reaproveitado sem confirmação na ficha SHA-exata.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:blood_brand` | [Blood Brand](blood-brand.md) | 5 | RARE | 4.0 | INSTANT | `100 + 75*(n-1)` | `35 + 10*(n-1)` |
| `apprenticecodex:bloody_arrow` | [Bloody Arrow](blood-arrow.md) | 10 | UNCOMMON | 8.0 | LONG | `800 + 150*(n-1)` | `35 + 5*(n-1)` |
| `apprenticecodex:higanbana` | [Higanbana](higanbana.md) | 5 | COMMON | 4.0 | INSTANT | `100 + 100*(n-1)` | `40 + 20*(n-1)` |
| `apprenticecodex:mist_form` | [Mist Form](mist-form.md) | 3 | EPIC | 30.0 | LONG | `50 + 15*(n-1)` | `150 + 30*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. Chaves de dano relacionadas neste lote: `BLOODY_ARROW`; quando declaradas, `DamageMultiplierKey` tem default `1.0` e faixa `[0.1,10.0]`, sem leitura da configuração instalada.

## Resumo das raízes

- **Higanbana** — fixed four-hit summoned cursed blade sequence with 50% delivered-damage healing according to the provider guide.
- **Mist Form** — temporary mist-state mobility/phasing/awareness suppression with severe fire/Holy vulnerability.
- **Blood Brand** — low-impact branding projectile; death-triggered AoE blood burst with delivered-damage healing and stronger Higanbana interaction.
- **Bloody Arrow** — flecha de sangue com orbes coletáveis e cura proporcional ao dano entregue.

Componentes como entidades, projéteis, orbes, cast data, runtimes, pacotes, efeitos, tipos de dano e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
