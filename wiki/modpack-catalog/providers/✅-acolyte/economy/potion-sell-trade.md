# PotionSellTrade — poção selecionada pelo registro

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: ...$PotionSellTrade; ...HornMerchantEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`PotionSellTrade(Potion)` aceita uma poção explícita; o merchant passa **null** @85–144. Nesse caso a fábrica seleciona uniformemente entre objetos de `BuiltInRegistries.POTION` cuja lista de efeitos **não está vazia** (`lambda$new$0` @0–17). Não filtra benefício/dano, escola ou namespace; o denominador depende dos registros efetivos. Se não houver candidato ou a poção continuar null, usa `Potions.AWKWARD` @65–80.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`lambda$new$1` @0–64 resolve a poção (stream → filtro → `toList` → `nextInt`), @81–133 lê o **primeiro efeito** e @133–219 constrói item, componente e oferta. O `HornMerchantEntity` cria `PotionSellTrade(null)` e a disputa com `ExilirSellTrade(false,false)` por shuffle limitado a 1, categoria 1/2.

## 3. Efeitos primários e secundários

Entrega **1** `minecraft:potion` com `DataComponents.POTION_CONTENTS` apontando ao holder da poção @133–166. Para o primeiro efeito somente: amplificador `a = getAmplifier()` @115–120 e quociente inteiro `d = getDuration() / 1200` @122–130 (`idiv`, truncamento Java). Efeitos restantes não entram na fórmula.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Custo-base: **U{3,4} + 2a + d Demon Horns** (@170–186: `nextIntBetweenInclusive(3,4)` + `a×2` + `d`). Limite **3** usos, XP **1**, priceMultiplier **0,05** @207–214. Sem filtro de escola ou benefício; duração/amplificador não são normalizados pela classe. A posição de registros e duplicatas de efeito não formam um pool fixo garantido. N/A para AOE e cooldown próprio.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`PotionSellTrade.<init>(Potion)` @0–10; `lambda$new$1` @0–80 (seleção/fallback), @81–133 (primeiro efeito), @133–219 (componentes/oferta); `lambda$new$0` @0–17 (filtro). `HornMerchantEntity.updateTrades` @85–144 (caller null). Estende o `SimpleTrade` de Acolyte. Cadeia para no registro de poções e no merchant; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

A fábrica cria ofertas, não aplica o efeito do produto nem registra uma magia. Iron's permanece proprietário de suas magias/itens/loot; Acolyte possui a política de seleção e preço. O débito, a entrega de stack e a UI passam ao merchant vanilla. Não há hook mutador homologado, API estável prometida ou autorização técnica para duplicar rewards/consumo. Nomes/assinaturas são alvos candidatos de observação `NOT_VERIFIED`.

Os preços são custos-base construídos, sem prometer o preço efetivo do menu após regras externas. Limite de usos é o `maxUses` da oferta; não é cooldown. Nenhuma fábrica implementa timer de refresh/restock ou persistência própria. Ver [Horn Merchant](../entities/horn-merchant.md) para geração, esgotamento, XP e save. Não supor reposição diária.

## 7. Interoperabilidade e design de perks

A escolha depende dos registros efetivos do Iron's/vanilla e de data packs; a factory não concede o efeito. Não usar a fórmula de preço como dano, duração ou escala de perk. Sem hook homologado: `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: boot, geração com registros efetivos, pool vazio, esgotamento, débito/entrega/XP uma única vez, preço efetivo, relog/reload, dois jogadores e proteção. Igualdade publisher↔instalado comprovada por SHA-1/SHA-256 idênticos no JAR físico auditado.

Evidência: bytecode SHA-exato, `idiv` @130 confirmado; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §4.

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
