# Apprentice's Codex 1.0.1.1 — Holy

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Holy observado no `SpellRegistry.java` do artefato: **6/6** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:divine_possession` | Divine Possession | 1 | Legendary | 300.0 s | Instant | `0 + 50*(n-1)` | `600 + 200*(n-1)` |
| `apprenticecodex:force_field` | Force Field | 3 | Epic | 15.0 s | Continuous | `100 + 20*(n-1)` | `15 + 0*(n-1)` |
| `apprenticecodex:illuminate_stellar` | Illuminate Stellar | 1 | Legendary | 0.0 s | Instant | `100 + 50*(n-1)` | `80 + 80*(n-1)` |
| `apprenticecodex:mage_light` | Mage Light | 1 | Uncommon | 0.5 s | Instant | `100 + 25*(n-1)` | `20 + 0*(n-1)` |
| `apprenticecodex:mana_charge` | Mana Charge | 3 | Legendary | 120.0 s | Continuous | `50 + 25*(n-1)` | `0 + 0*(n-1)` |
| `apprenticecodex:mana_mending` | Mana Mending | 3 | Legendary | 30.0 s | Continuous | `100 + 50*(n-1)` | `25 + 0*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. As chaves `MANA_CHARGE` e `ILLUMINATE_STELLAR` de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]`; os valores instalados não foram lidos.

## Resumo das raízes

- **Divine Possession** — buff de caster com gate de armadura completa que eleva o poder de escola considerado no ramo verificado do mixin.
- **Force Field** — barreira contínua que cancela dano, intercepta projéteis e drena mana por acerto.
- **Illuminate Stellar** — salva de 3–4 estrelas em leque com atraso de drift/espera e dano único por impacto.
- **Mage Light** — tocha luminosa posicionável por raycast, com alcance escalado por poder e custo por distância.
- **Mana Charge** — canalização que recupera mana em pulsos de 10 ticks.
- **Mana Mending** — reparo contínuo de um item travado, com fração pendente e bônus de processo provider-owned.

Componentes como entidades, eventos, tipos de dano, efeitos, blocos e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais. As cinco raízes Holy restantes permanecem em estado documental antigo, sem contrato SHA-exato certificado neste lote.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
