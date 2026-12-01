# RandomScrollTrade — scroll de magia do host

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: ...$RandomScrollTrade; ...HornMerchantEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`RandomScrollTrade(SpellFilter)` mantém o filtro, uma stack `ItemRegistry.SCROLL`, segundo custo **vazio**, `maxTrades=1`, XP **5**, priceMultiplier **0,05** e qualidade padrão **[0,1]**. O overload `(SpellFilter,float minQuality,float maxQuality)` substitui somente os limites @0–15. Implementa diretamente `VillagerTrades$ItemListing`.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`getOffer` @0–17 chama `SpellFilter.getRandomSpell(random)`; se o retorno for `SpellRegistry.none()`, retorna **null**. O pool, exclusões e pesos do filtro pertencem à versão/configuração de Iron's instalada; o filtro vazio usado pelo merchant não fixa uma lista de spells de Acolyte. @18–64 calcula nível e preenche a stack via `ISpellContainer.createScrollContainer(spell, nível, stack)` @54–64.

## 3. Efeitos primários e secundários

Para máximo de nível `M` do spell escolhido, o nível é inteiro uniforme **inclusivo** entre `1 + trunc(M × minQuality)` e `1 + trunc((M−1) × maxQuality)` @18–47 (`f2i`, truncamento em direção a zero). Custo-base **3 × rarityValue(spell, nível) + U{3,4} Demon Horns** @65–85. A factory não cobra mana e não lança a magia: apenas preenche a stack do host.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Qualidade padrão [0,1]; o merchant usa sempre **[0, 0,25]** e cria outro com **[0,3, 0,8]** quando `nextFloat() < 0,7` @171–237 — chance **70%**, não segunda oferta garantida. Nulos são removidos ao final @411–420. 1 uso, XP 5, multiplicador 0,05. A factory guarda uma stack reutilizada por instância; reutilizar a factory em chamadas adicionais não é hook imutável certificado. N/A para AOE/duração próprias.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`RandomScrollTrade.<init>(SpellFilter)` @0–62 e overload @0–15; `getOffer` @0–17 (seleção/none), @18–64 (nível/container), @65–132 (raridade/preço/oferta). `HornMerchantEntity.updateTrades` @171–237 e @411–420 (consumidores e limpeza). Cadeia para no `SpellFilter` e `ISpellContainer` do host; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

A fábrica cria ofertas, não aplica o efeito do produto nem registra uma magia. Iron's permanece proprietário de suas magias/itens/loot; Acolyte possui a política de seleção e preço. O débito, a entrega de stack e a UI passam ao merchant vanilla. Não há hook mutador homologado, API estável prometida ou autorização técnica para duplicar rewards/consumo. Nomes/assinaturas são alvos candidatos de observação `NOT_VERIFIED`.

Os preços são custos-base construídos, sem prometer o preço efetivo do menu após regras externas. Limite de usos é o `maxUses` da oferta; não é cooldown. Nenhuma fábrica implementa timer de refresh/restock ou persistência própria. Ver [Horn Merchant](../entities/horn-merchant.md) para geração, esgotamento, XP e save. Não supor reposição diária.

## 7. Interoperabilidade e design de perks

Spell, nível, container e raridade são autoridade do Iron's; Acolyte apenas precifica a oferta. Não usar o nível calculado como escala de perk nem homologar reutilização da stack como hook. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: boot, geração com registros efetivos, pool vazio, esgotamento, débito/entrega/XP uma única vez, preço efetivo, relog/reload, dois jogadores e proteção. Igualdade publisher↔instalado comprovada por SHA-1/SHA-256 idênticos no JAR físico auditado.

Evidência: bytecode SHA-exato; fórmula de nível @18–47 e custo @65–85 verificados na segunda leitura; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §4.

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
