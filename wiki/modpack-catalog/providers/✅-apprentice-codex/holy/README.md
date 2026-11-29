# Apprentice's Codex 1.0.1.1 — Holy

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Holy observado no `SpellRegistry.java` do artefato: **14/14** no recorte examinado. IDs numéricos de registry não foram inferidos. A contagem é documental e não encerra o universo integral do provider.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:divine_possession` | Divine Possession | 1 | Legendary | 300.0 s | Instant | `0 + 50*(n-1)` | `600 + 200*(n-1)` |
| `apprenticecodex:force_field` | Force Field | 3 | Epic | 15.0 s | Continuous | `100 + 20*(n-1)` | `15 + 0*(n-1)` |
| `apprenticecodex:illuminate_stellar` | Illuminate Stellar | 1 | Legendary | 0.0 s | Instant | `100 + 50*(n-1)` | `80 + 80*(n-1)` |
| `apprenticecodex:mage_light` | Mage Light | 1 | Uncommon | 0.5 s | Instant | `100 + 25*(n-1)` | `20 + 0*(n-1)` |
| `apprenticecodex:mana_charge` | Mana Charge | 3 | Legendary | 120.0 s | Continuous | `50 + 25*(n-1)` | `0 + 0*(n-1)` |
| `apprenticecodex:mana_mending` | Mana Mending | 3 | Legendary | 30.0 s | Continuous | `100 + 50*(n-1)` | `25 + 0*(n-1)` |
| `apprenticecodex:mystic_shield` | Mystic Shield | 3 | Rare | 15.0 s | Continuous | `50 + 25*(n-1)` | `15 + 3*(n-1)` |
| `apprenticecodex:phalanx_charge` | Phalanx Charge | 4 | Uncommon | 4.0 s | Continuous | `100 + 30*(n-1)` | `15 + 5*(n-1)` |
| `apprenticecodex:sense_evil` | Sense Evil | 3 | Epic | 10.0 s | Instant | `100 + 50*(n-1)` | `70 + 25*(n-1)` |
| `apprenticecodex:unite_luna` | Unite Luna | 1 | Legendary | 0.0 s | Instant | `100 + 100*(n-1)` | `160 + 160*(n-1)` |
| `apprenticecodex:wizardlamp` | Wizardlamp | 1 | Rare | 0.5 s | Instant | `0 + 0*(n-1)` | `50 + 0*(n-1)` |
| `apprenticecodex:idol_reconstruction` | [Idol Reconstruction](idol-reconstruction.md) | 1 | EPIC | 10.0 | CONTINUOUS | `0 + 0*(n-1)` | `10 + 0*(n-1)` |
| `apprenticecodex:lock_on_ray` | [Lock On Ray](lock-on-ray.md) | 3 | LEGENDARY | 12.0 | CONTINUOUS | `200 + 50*(n-1)` | `15 + 5*(n-1)` |
| `apprenticecodex:sacred_arrow` | [Sacred Arrow](sacred-arrow.md) | 10 | RARE | 8.0 | LONG | `800 + 150*(n-1)` | `40 + 10*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. As chaves `MANA_CHARGE`, `ILLUMINATE_STELLAR`, `MYSTIC_SHIELD`, `PHALANX_CHARGE`, `UNITE_LUNA`, `LOCK_ON_RAY` e `SACRED_ARROW` de `DamageMultiplierKey` têm default declarado `1.0` e faixa `[0.1,10.0]`; os valores instalados não foram lidos.

## Resumo das raízes

- **Divine Possession** — buff de caster com gate de armadura completa que eleva o poder de escola considerado no ramo verificado do mixin.
- **Force Field** — barreira contínua que cancela dano, intercepta projéteis e drena mana por acerto.
- **Illuminate Stellar** — salva de 3–4 estrelas em leque com atraso de drift/espera e dano único por impacto.
- **Mage Light** — tocha luminosa posicionável por raycast, com alcance escalado por poder e custo por distância.
- **Mana Charge** — canalização que recupera mana em pulsos de 10 ticks.
- **Mana Mending** - reparo contínuo de um item travado, com fração pendente e bônus de processo provider-owned.
- **Mystic Shield** - defesa frontal contínua que acumula o dano bloqueado e o devolve em um projétil no fim do cast.
- **Phalanx Charge** - carga contínua com arma invocada que mantém guarda e termina em estocada/feixe de curta duração.
- **Sense Evil** - varredura instantânea de mortos-vivos e spawners com destaque visual por pacote de cliente, sem dano.
- **Unite Luna** - projétil lendário de trajetória curta que explode em cubo, com variante maior sob anti-magia.
- **Wizardlamp** - colocação instantânea de lanterna flutuante com posição validada no cliente e no servidor.
- **Idol Reconstruction** — reconstrução acelerada do Undying Emblem a partir do cooldown restante.
- **Lock On Ray** — trava de alvo em 48 blocos com lasers periódicos.
- **Sacred Arrow** — flecha de marcação com homing curto e penetração reduzida.

Componentes como entidades, eventos, tipos de dano, efeitos, blocos e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais. Todas as catorze raízes Holy observadas no artefato foram reancoradas ao JAR 1.0.1.1 com contrato SHA-exato certificado.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
