# MiscSellTrade — vinte ofertas de materiais

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: ...$MiscSellTrade; ...$MiscSellTrade$MiscEntry; ...HornMerchantEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`MiscEntry(Item item,int count,int cost,int maxUses)` é um record de dados. As referências `ItemRegistry.*` abaixo pertencem ao Iron's; as demais são vanilla. Todas as ofertas usam Demon Horn como custo, XP **5** e priceMultiplier **0,05**, sem segundo custo.

| Produto/referência | Quantidade | Custo Demon Horn | Max uses |
|---|---:|---:|---:|
| `minecraft:fire_charge` | 3 | 1 | 12 |
| `minecraft:amethyst_shard` | 4 | 1 | 16 |
| `minecraft:rabbit_foot` | 1 | 1 | 4 |
| `minecraft:phantom_membrane` | 1 | 2 | 6 |
| `minecraft:pufferfish` | 1 | 1 | 8 |
| `minecraft:ominous_bottle` | 1 | 4 | 2 |
| `minecraft:golden_apple` | 1 | 5 | 3 |
| `minecraft:slime_ball` | 4 | 1 | 12 |
| `minecraft:armadillo_scute` | 2 | 4 | 6 |
| `minecraft:dragon_breath` | 3 | 8 | 2 |
| `minecraft:wind_charge` | 7 | 2 | 10 |
| `minecraft:fermented_spider_eye` | 2 | 1 | 8 |
| `minecraft:skeleton_skull` | 1 | 6 | 1 |
| `minecraft:experience_bottle` | 12 | 3 | 10 |
| `minecraft:soul_lantern` | 3 | 1 | 12 |
| `ItemRegistry.ARCANE_ESSENCE` | 5 | 1 | 12 |
| `ItemRegistry.HOGSKIN` | 1 | 1 | 8 |
| `ItemRegistry.ARCANE_INGOT` | 1 | 2 | 1 |
| `minecraft:magma_cream` | 2 | 1 | 10 |
| `minecraft:ghast_tear` | 1 | 3 | 4 |

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`createOffer(MiscEntry)` produz uma `MerchantOffer` @0–49; `getOffer(Entity,RandomSource)` isolado escolhe uma entrada uniforme @0–30. O merchant **não usa esse `getOffer`**: `updateTrades` @10–58 copia as 20 entradas, chama `Collections.shuffle` e cria ofertas das primeiras **2**, sem reposição. Cada entrada tem chance de inclusão **2/20 = 10%** por geração, com dependência entre as duas escolhas. Não há pesos adicionais.

## 3. Efeitos primários e secundários

Entrega as stacks das duas entradas selecionadas, com quantidades, custos e usos da tabela. A `ominous bottle` desta oferta é stack comum: nenhum `OMINOUS_BOTTLE_AMPLIFIER=4` é escrito aqui; esse componente pertence ao brewing com Dark Horn, superfície diferente.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Vinte entradas fixas em `<clinit>` @0–380; XP 5; priceMultiplier 0,05; seleção do merchant 2 de 20 por shuffle. `MiscEntry.<init>` @0–25 fixa a ordem count/cost/maxUses. N/A para AOE, duração e mana.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`MiscSellTrade.<clinit>` @0–380 (20 entradas), `MiscEntry.<init>` @0–25, `getOffer` @0–30, `createOffer` @0–49. `HornMerchantEntity.updateTrades` @10–58 (shuffle e duas entradas sem repetição). Implementa diretamente `VillagerTrades$ItemListing`. Cadeia para no merchant vanilla; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

A fábrica cria ofertas, não aplica o efeito do produto nem registra uma magia. Iron's permanece proprietário de suas magias/itens/loot; Acolyte possui a política de seleção e preço. O débito, a entrega de stack e a UI passam ao merchant vanilla. Não há hook mutador homologado, API estável prometida ou autorização técnica para duplicar rewards/consumo. Nomes/assinaturas são alvos candidatos de observação `NOT_VERIFIED`.

Os preços são custos-base construídos, sem prometer o preço efetivo do menu após regras externas. Limite de usos é o `maxUses` da oferta; não é cooldown. Nenhuma fábrica implementa timer de refresh/restock ou persistência própria. Ver [Horn Merchant](../entities/horn-merchant.md) para geração, esgotamento, XP e save. Não supor reposição diária.

## 7. Interoperabilidade e design de perks

A taxa de inclusão 10% é construída pelo shuffle do merchant, não um peso configurável. Não replicar a seleção como spawn/loot de perk nem duplicar o débito. Sem hook homologado: `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: boot, geração com registros efetivos, pool vazio, esgotamento, débito/entrega/XP uma única vez, preço efetivo, relog/reload, dois jogadores e proteção. Igualdade publisher↔instalado comprovada por SHA-1/SHA-256 idênticos no JAR físico auditado.

Evidência: bytecode SHA-exato; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §4.

Auditoria SHA-exata (2026-11-30): segunda leitura própria de PCs e constantes com `javap -p -s -c -constants` no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Classe(s), método(s), opções TOML e IDs provados no JAR SHA-exato. | [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §1–4 |
| Comportamento | Seleção, oferta/config e consumidor verificados no bytecode, sem efeito de produto aplicado. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Constantes, intervalos, fórmulas e PCs listados na seção 4 e no dossiê. | Esta ficha, seção 4; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | N/A — superfície de config/fábrica sem alvo, AOE ou duração próprios. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Custo-base em Demon/Dark Horn, usos e XP construídos; sem XP de perk ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Acolyte (seleção/preço/config) vs. host (produtos) vs. vanilla (merchant); sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, config efetiva e QA pendentes. | [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
