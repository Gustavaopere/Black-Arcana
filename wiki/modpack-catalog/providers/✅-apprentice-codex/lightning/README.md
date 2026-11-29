# Apprentice's Codex 1.0.1.1 — Lightning

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Lightning observado no `SpellRegistry.java` do artefato: **11/11** no recorte examinado. A contagem não encerra o universo integral do provider. IDs numéricos de registry não foram inferidos.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:sky_edge` | Sky Edge | 5 | Rare | 8.0 s | Long | `500 + 0*(n-1)` | `80 + 15*(n-1)` |
| `apprenticecodex:commence_fire` | Commence Fire | 5 | Uncommon | 12.0 s | Long | `100 + 30*(n-1)` | `100 + 30*(n-1)` |
| `apprenticecodex:quick_arms` | Quick Arms | 5 | Common | 8.0 s | Instant | `100 + 20*(n-1)` | `75 + 20*(n-1)` |
| `apprenticecodex:breaching_enemy` | Breaching Enemy | 5 | Rare | 12.0 s | Long | `100 + 100*(n-1)` | `60 + 15*(n-1)` |
| `apprenticecodex:bullet_stream` | Bullet Stream | 3 | Epic | 12.0 s | Continuous | `20 + 100*(n-1)` | `3 + 2*(n-1)` |
| `apprenticecodex:fly_swatter` | Fly Swatter | 3 | Epic | 12.0 s | Long | `100 + 50*(n-1)` | `70 + 20*(n-1)` |
| `apprenticecodex:shock` | Shock | 10 | Common | 1.0 s | Instant | `500 + 50*(n-1)` | `15 + 2*(n-1)` |
| `apprenticecodex:dual_acrobat` | Dual Acrobat | 5 | Uncommon | 12.0 s | Continuous | `75 + 65*(n-1)` | `5 + 5*(n-1)` |
| `apprenticecodex:field_overseer` | Field Overseer | 5 | Uncommon | 30.0 s | Long | `1200 + 200*(n-1)` | `50 + 20*(n-1)` |
| `apprenticecodex:shiden` | Shiden | 5 | Rare | 10.0 s | Long | `1600 + 400*(n-1)` | `50 + 15*(n-1)` |
| `apprenticecodex:lightning_arrow` | [Lightning Arrow](lightning-arrow.md) | 10 | UNCOMMON | 8.0 | LONG | `1000 + 200*(n-1)` | `40 + 10*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. A chave `LIGHTNING_ARROW` de `DamageMultiplierKey` relacionada a este recorte têm default declarado `1.0` e faixa `[0.1,10.0]`; os valores instalados não foram lidos. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é configuração separada do servidor, não duração de magia.

## Resumo das raízes

- **Sky Edge** — salva atrasada de projéteis com contagem condicional e imprecisão controlada.
- **Commence Fire** — rifle invocado com seis recasts, headshot amplificado e gate de recoil.
- **Quick Arms** — pistola instantânea de rajada curta com gates de disparo.
- **Breaching Enemy** — escopeta de curto alcance com doze pellets e arma retida após o disparo.
- **Bullet Stream** — metralhadora canalizada com spin-up e dano aditivo fixo.
- **Fly Swatter** — lançador com trava de alvo, até oito ativações e sincronização dedicada.
- **Shock** — choque instantâneo com dupla assistência de raio e bolt de fallback visual.
- **Dual Acrobat** — SMG contínua com dano recalculado a cada tick de cast.
- **Field Overseer** — torre posicionada com recursos próprios, raio 24 e dois recasts.
- **Shiden** — katana de corte com penetração de bloqueio dependente de nível.
- **Lightning Arrow** — flecha rápida com varredura tubular dedicada e dano pontual.

Componentes como projéteis, armas invocadas, cast data, entidades, pacotes, eventos internos, tipos de dano e callbacks pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.
