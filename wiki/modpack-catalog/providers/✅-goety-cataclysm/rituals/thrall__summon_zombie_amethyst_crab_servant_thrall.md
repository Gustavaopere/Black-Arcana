# Goety Cataclysm 1.21.1-1.8.2 — ritual `thrall__summon_zombie_amethyst_crab_servant_thrall`

Estado: **✅ catalogado / `COUNTED_EXACT`** · **⚠️ físico/Survival/integração não testados**.

## Identidade do ritual no JAR

- **Recipe path literal:** `data/goety_cataclysm/recipe/thrall/summon_zombie_amethyst_crab_servant_thrall.json`.
- **Recipe type:** `goety:ritual`.
- **Subtipo `ritual_type`:** `goety:summon_tamed`.
- **Outcome semântico exato:** `goety_cataclysm:zombie_amethyst_crab`.
- **`result_ids` do scanner:** `goety:jei_dummy/none`.
- **Conditions de topo capturadas:** `[]`.
- **Classificação editorial factual:** `SUMMON_THRALL`.
- **Posição na lista não-Focus:** 24/24; índice no arquivo: 48/48.
- **Artefato:** `goety_cataclysm-1.21.1-1.8.2.jar`, SHA-1 físico/publicador `4e3052a082200371b36e1a88fdce05e294d82757`; CurseForge `1224214 / 8518940`.
- **Evidência:** [matriz 48/48](../RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md) e [auditoria SHA-matched #38190078609](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38190078609).
- **Delta no ledger:** **+0 novas identidades semânticas**; este ritual já integrava os 24 objetos `COUNTED_EXACT` não-Focus.

## Operação semântica limitada

O subtipo `goety:summon_tamed` comprova a classificação de invocação/thrall com outcome `goety_cataclysm:zombie_amethyst_crab`. Não implica uma second cast action ou propriedade de servant pelo Black Arcana.
O marcador `goety:jei_dummy/none` em `result_ids` é **placeholder**, não a entidade invocada/convertida e não uma identidade extra.

## Autoridade, limites e QA

Goety controla execução de rituais, Soul Energy e servant lifecycle; Cataclysm mantém entidades-base; Goety Cataclysm mantém as suas adaptações e recipes. Black Arcana não replica o engine ritual ou seus custos/efeitos. Sem interface provider-native demonstrada, a integração é **⛔ fail-closed**.

**NÃO VERIFICADOS individualmente:** inputs/ingredientes, custos, Soul, duração, target anterior, configuração, progressão, owner, dano, persistência, cliente, dedicated server com pack real, multiplayer e Survival. A absence de conditions de topo não valida receita executável.

[Inventário canônico](../RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md) · [auditoria agregada](../EXACT-1.21.1-1.8.2-ARTIFACT-AUDIT.md) · [README](../README.md). Documentação clean-room factual, sem redistribuição de material ARR.

## 1. Identidade e proveniência

- Provider dono do conteúdo: Goety Cataclysm, mod ID `goety_cataclysm` (addon sobre Goety + L_Ender's Cataclysm).
- Versão exata do mod: 1.21.1-1.8.2; JAR: `goety_cataclysm-1.21.1-1.8.2.jar`; SHA-1 físico = publisher `4e3052a082200371b36e1a88fdce05e294d82757` (auditoria hash-matched; CurseForge project/file `1224214 / 8518940`).
- Registro: inicializador auditado com 0 branches, 0 referências a `GCSpellConfig` e 0 flags enable/disable-like registradas na verificação restrita.

- Identidade do objeto: outcome semântico `goety_cataclysm:zombie_amethyst_crab`.
- Recipe path literal: `data/goety_cataclysm/recipe/thrall/summon_zombie_amethyst_crab_servant_thrall.json`.

## 2. Ativação, causalidade e condições

- Recipe path literal: `data/goety_cataclysm/recipe/thrall/summon_zombie_amethyst_crab_servant_thrall.json`.
- Gatilhos/condições detalhadas (requisitos, custos, cooldown, guards, condições de cancelamento): NÃO VERIFICADO — ver seções "Identidade comprovada" / "Identidade do ritual no JAR" e "Limites da evidência" da ficha.

## 3. Efeitos primários e secundários

- Outcome semântico: `goety_cataclysm:zombie_amethyst_crab`.
- Efeitos reais aplicados (dano, cura, status, summons, alterações de mundo, etc.): NÃO VERIFICADO — ver "Limites da evidência" da ficha.

## 4. Parâmetros e fórmulas exatos

- Parâmetros exatos (alcance, AOE, tipo de alvo, projéteis, duração/ticks, cooldown, custos, dano, potência, multiplicadores, escalonamento, probabilidade, unidades): NÃO VERIFICADO — ver "Limites da evidência" da ficha; ausência não fundamenta default/clamp sem evidência.

## 5. Grafo técnico e consumidores

- Registry/initializer auditado: 0 branches, 0 referências a `GCSpellConfig` e 0 flags enable/disable-like registradas na verificação restrita (0 referências = 0 callsites observáveis nesse recorte).
- Classes, métodos, fields, signatures, resources/tags, chamadas e offsets: NÃO VERIFICADO no recorte estático permitido — ver "Limites da evidência" da ficha.

## 6. Autoria, estado e persistência

- Estado do objeto: catalogado / `COUNTED_EXACT` pela auditoria de JAR hash-matched; autoria rastreável via git history do Black-Arcana repo; persistência/NBT/deserialização: NÃO VERIFICADO.

## 7. Interoperabilidade e design de perks

- Parâmetros que perks, atributos e Mastery poderiam alterar: NÃO VERIFICADO (potencial conceitual não equivale a hook confirmado).
- Pontos de extensão existentes/potenciais, authority do provider, riscos causais: ver "Autoridade e clean-room" / "Autoridade, limites e QA" da ficha; Black Arcana não pode duplicar costs, efeitos, summons, recursos, hooks ou cast pipelines; bridge futura exige contrato exato e prova causal, sob fail-closed.

## 8. Validação e pendências

- Evidências: JAR hash-matched (`4e3052a082200371b36e1a88fdce05e294d82757`), audit EXACT-1.21.1-1.8.2-ARTIFACT-AUDIT.md, RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md, FOCUS-CARDS-1.21.1-1.8.2.md.
- Pendências por design do escopo nível 2: inputs/ingredientes, custos, Soul Energy, duração, configuração, target anterior, owner, dano, persistência, registry ID executável e QA física — ver "Limites da evidência" / "NÃO VERIFICADOS individualmente" da ficha.
