# Apprentice's Codex 1.0.1.1 — Nature

Artefato físico: `apprentice_codex-1.0.1.1-mc1.21.1.jar` (SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`; SHA-1 `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF`). Versão declarada: `1.0.1.1`.

Registry Nature observado no `SpellRegistry.java` do artefato: **12/12 no recorte examinado**. IDs numéricos de registry não foram inferidos. O recorte não encerra o universo integral do provider.

O README anterior identificava o source pin `hexqua/apprentice_codex@305ea6aef7bb9642a9d1fc2b9042f3dfb2ce5b2e` (0.9.7.1). Ele permanece apenas como histórico documental; nenhum valor abaixo foi reaproveitado sem confirmação no JAR físico 1.0.1.1.

| Registry ID | Nome | Nível máx. declarado | Raridade mín. declarada | Cooldown declarado | Cast | Poder declarado | Mana declarada |
|---|---|---|---|---|---|---|---|
| `apprenticecodex:compound_phial` | Compound Phial | 10 | Common | 1.0 s | Long | `100 + 15*(n-1)` | `10 + 4*(n-1)` |
| `apprenticecodex:tiny_lumberjack` | Tiny Lumberjack | 3 | Rare | 20.0 s | Continuous | `100 + 50*(n-1)` | `10 + 5*(n-1)` |
| `apprenticecodex:graced_rain` | Graced Rain | 3 | Epic | 20.0 s | Continuous | `100 + 50*(n-1)` | `15 + 5*(n-1)` |
| `apprenticecodex:world_flatter` | World Flatter | 3 | Rare | 20.0 s | Continuous | `100 + 50*(n-1)` | `10 + 5*(n-1)` |
| `apprenticecodex:earth_forge` | Earth Forge | 1 | Uncommon | 1.0 s | Instant | `100 + 0*(n-1)` | `20 + 0*(n-1)` |
| `apprenticecodex:grind_runner` | Grind Runner | 3 | Rare | 20.0 s | Continuous | `100 + 50*(n-1)` | `20 + 5*(n-1)` |
| `apprenticecodex:treasure_divination` | Treasure Divination | 3 | Epic | 30.0 s | Continuous | `400 + 400*(n-1)` | `20 + 0*(n-1)` |
| `apprenticecodex:healing_bloom` | Healing Bloom | 3 | Rare | 300.0 s | Long | `100 + 100*(n-1)` | `100 + 20*(n-1)` |
| `apprenticecodex:harvest_moon` | Harvest Moon | 4 | Uncommon | 20.0 s | Long | `12 + 12*(n-1)` | `60 + 20*(n-1)` |
| `apprenticecodex:extract` | Extract | 1 | Rare | 0.5 s | Long | `100 + 100*(n-1)` | `30 + 90*(n-1)` |
| `apprenticecodex:heavenly_fist` | Heavenly Fist | 3 | Rare | 20.0 s | Instant | `100 + 50*(n-1)` | `80 + 20*(n-1)` |
| `apprenticecodex:terra_resonance` | Terra Resonance | 3 | Rare | 10.0 s | Long | `12 + 8*(n-1)` | `80 + 10*(n-1)` |

Todos os valores acima são coeficientes/defaults lidos no JAR 1.0.1.1. Mana, cooldown, spell power, nível, raridade e escola efetivos são produzidos por `AbstractSpell`/`SpellConfigManager`, atributos, Curios e eventos do host; permanecem **NÃO VERIFICADOS**. As chaves de `DamageMultiplierKey` deste recorte têm default declarado `1.0` e faixa `[0.1,10.0]`; os valores instalados não foram lidos. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` é configuração separada do servidor, não duração de magia.

## Resumo das raízes

- **Compound Phial** — frasco de splash com raio escalado por nível de spell.
- **Tiny Lumberjack** — serra canalizada que classifica troncos/folhas e acelera a derrubada por quantidade.
- **Graced Rain** — nuvem de cura contínua com alvo seguido ou âncora de bloco/posição.
- **World Flatter** — broca canalizada com penetração de armadura escalada por poder e ferramenta fictícia.
- **Earth Forge** — conversão localizada em terra com plano revalidado e job escalonado.
- **Grind Runner** — roda canalizada que processa itens e causa dano por contato.
- **Treasure Divination** — varredura cúbica limitada do tesouro mais próximo, com cancelamento por ruído.
- **Healing Bloom** — flor posicionada, uma por jogador, com frutos de cura periódicos.
- **Harvest Moon** — colheita em lote com orçamento por tick e tosquia condicionada a Craftsmans Delight.
- **Extract** — extração de dose de frasco alquímico em projétil de poção, com amplify por poder.
- **Heavenly Fist** — golpe instantâneo com prioridade de alvo e processamento opcional de itens.
- **Terra Resonance** — ressonância de terreno com caixa ímpar e busca orçamentada em chunks carregados.

Componentes como projéteis, armas invocadas, jobs/managers, entidades, cast data, classificadores e pontes opcionais pertencem à raiz semântica correspondente; não são contados como magias adicionais.

## Limites

Cada ficha reancorada é `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR`, com `mutating_hook=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED` e `perk_certification=NOT_CERTIFIED`. Nenhuma homologação de perk, configuração instalada, QA físico, universo integral do provider ou implementação na `main` é afirmada.

A evidência técnica compartilhada está em [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
