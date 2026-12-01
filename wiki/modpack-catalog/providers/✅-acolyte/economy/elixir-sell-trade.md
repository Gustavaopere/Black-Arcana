# ExilirSellTrade — elixires lesser/greater

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: net.raptorzizi.acolyte.player.AdditionalWanderingHornTrades$ExilirSellTrade; net.raptorzizi.acolyte.entity.mobs.horn_merchant.HornMerchantEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Nome binário preservado: **`ExilirSellTrade`** (grafia do JAR). Fábrica de ofertas do Horn Merchant, sem registro de item ou magia própria. Construtor `(boolean onlyLesser, boolean onlyGreater)`; a lambda captura em ordem `onlyGreater`, `onlyLesser` (`iload_2` antes de `iload_1` no `<init>` @0–11, nomes da LocalVariableTable).

| Grupo | Referências exatas de `ItemRegistry` do host | Chance por item dentro do grupo | Custo Demon Horn | Usos | XP | Mult. |
|---|---|---|---:|---:|---:|---:|
| lesser | `EVASION_ELIXIR`, `OAKSKIN_ELIXIR`, `INVISIBILITY_ELIXIR` | 1/3 | U{2,3} | 3 | 1 | 0,05 |
| greater | `GREATER_EVASION_ELIXIR`, `GREATER_OAKSKIN_ELIXIR`, `GREATER_INVISIBILITY_ELIXIR`, `GREATER_HEALING_POTION` | 1/4 | U{3,4} | 3 | 1 | 0,05 |

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`lambda$new$0` constrói as duas listas @0–71 e decide o grupo @73–151: greater se `onlyGreater=true` (flag2), ou se `onlyLesser=false` e `nextBoolean()` for true; se ambos forem true, greater prevalece. A seleção dentro do grupo é `nextInt(list.size())` uniforme. O `HornMerchantEntity.updateTrades` chama `(false,false)` @97–103 e coloca esta fábrica em par com `PotionSellTrade(null)`, embaralhado e limitado a 1 @85–144.

## 3. Efeitos primários e secundários

Entrega **1 unidade** do elixir selecionado por `new ItemStack(Item)` @201–207, com custo em Demon Horn @153–177 e `MerchantOffer(...,3,1,0.05f)` @210–214. O efeito do elixir pertence ao Iron's; a factory não o aplica. A categoria potion/elixir disputa um slot com `PotionSellTrade`, **1/2** antes da seleção do grupo; as sete opções não têm peso igual.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Preço lesser `U{2,3}`, greater `U{3,4}` (@153–177); 3 usos, XP 1, priceMultiplier 0,05. Seleção: 1/3 lesser, 1/4 greater; categoria 1/2. `U{a,b}` = `RandomSource.nextIntBetweenInclusive(a,b)`, inteiro inclusivo. N/A para AOE, duração, mana e cooldown próprios.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`ExilirSellTrade.<init>` @0–11 e LocalVariableTable (ordem das flags). `lambda$new$0` @0–71 (pools), @73–151 (decisão/seleção), @153–217 (preço/offer). `HornMerchantEntity.updateTrades` @85–144 (caller false/false e categoria). Cadeia: fábrica → `MerchantOffer` → merchant vanilla; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

A fábrica cria ofertas, não aplica o efeito do produto nem registra uma magia. Iron's permanece proprietário de suas magias/itens/loot; Acolyte possui a política de seleção e preço. O débito, a entrega de stack e a UI passam ao merchant vanilla. Não há hook mutador homologado, API estável prometida ou autorização técnica para duplicar rewards/consumo. Nomes/assinaturas são alvos candidatos de observação `NOT_VERIFIED`.

Os preços são custos-base construídos, sem prometer o preço efetivo do menu após regras externas. Limite de usos é o `maxUses` da oferta; não é cooldown. Nenhuma fábrica implementa timer de refresh/restock ou persistência própria. Ver [Horn Merchant](../entities/horn-merchant.md) para geração, esgotamento, XP e save. Não supor reposição diária.

## 7. Interoperabilidade e design de perks

A factory controla apenas seleção e preço; não homologa duplicação de reward, débito extra ou aplicação do efeito. Iron's detém os elixires; o merchant vanilla detém a transação. Sem hook mutador, API estável ou runtime dispatch verificados: `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: boot, geração com registros efetivos, pool vazio, esgotamento, débito/entrega/XP uma única vez, preço efetivo, relog/reload, dois jogadores e proteção. Igualdade publisher↔instalado comprovada por SHA-1/SHA-256 idênticos no JAR físico auditado.

Evidência: `javap -p -s -c -constants` no JAR SHA-exato; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §4.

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
