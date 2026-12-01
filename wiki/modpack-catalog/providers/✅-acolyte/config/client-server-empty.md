# Client and server config specs — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: net.raptorzizi.acolyte.config.ModClientConfigs; ...ModServerConfigs; net.raptorzizi.acolyte.AcolyteMod
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Dois specs **registrados e vazios** no artefato 1.0.3. `ModClientConfigs` e `ModServerConfigs` declaram apenas `builder(SPEC)` e o campo `SPEC`; nenhuma chamada `define`, `defineInRange` ou opção pública de gameplay aparece nesses `<clinit>()V` (PCs 0–19). Não há knobs client/server a catalogar neste release.

| Escopo | Arquivo registrado | Classe no archive | Evidência |
|---|---|---|---|
| `CLIENT` | `acolyte-client.toml` | `net/raptorzizi/acolyte/config/ModClientConfigs.class` | `<clinit>()V` PCs 0–19 |
| `SERVER` | `acolyte-server.toml` | `net/raptorzizi/acolyte/config/ModServerConfigs.class` | `<clinit>()V` PCs 0–19 |

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`AcolyteMod.<init>(Lnet/neoforged/bus/api/IEventBus;Lnet/neoforged/fml/ModContainer;)V` registra `COMMON` @77–98, `SERVER` @101–122 e `CLIENT` @125–146. O spec `COMMON` contém somente as famílias [placement](village-tavern-placement.md) e [weights](village-tavern-weights.md). As cinco regras de spawning pertencem a [gamerules](../systems/gamerules.md), não a opções inventadas de TOML.

N/A para gatilho de gameplay: não há valor lido nem callback de configuração nestes dois specs; a única ação é a construção do spec.

## 3. Efeitos primários e secundários

N/A — nenhum efeito de gameplay é produzido. O resultado observável é a **ausência** de knobs client/server neste release; o nome de arquivo registrado não prova que o TOML foi gerado ou carregado no pack montado.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

N/A para intervalos, defaults ou fórmulas: o bytecode não executa `define`/`defineInRange`. Parâmetros verificáveis são apenas os PCs de construção (`<clinit>()V` 0–19) e os PCs de registro em `AcolyteMod` (77–98, 101–122, 125–146).

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`net/raptorzizi/acolyte/config/ModClientConfigs.<clinit>()V` @0–19 e `ModServerConfigs.<clinit>()V` @0–19: `builder(SPEC)` e atribuição de `SPEC`, sem `define`. `AcolyteMod.<init>` @77–146: registro dos três specs. Cadeia: registro → spec vazio → nenhum consumidor de valor; sem ligação com `MerchantOffer` ou magia. Sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém o registro e o ciclo de vida dos specs; não há owner/caster/alvo, NBT, sincronização ou SavedData associados a uma opção (nenhuma existe). A ausência de arquivo físico gerado permanece pendente de QA; nenhum estado é inferido do nome registrado.

## 7. Interoperabilidade e design de perks

Não criar knobs hipotéticos nem tratar `acolyte-client.toml`/`acolyte-server.toml` como superfície configurável. Não há API, evento ou ponto mutador homologado; `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION` (fail-closed). `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: geração física dos TOMLs, boot dedicado, leitura efetiva pelo host, reload em jogo, dois jogadores e proteção. Segunda leitura própria confirmou ausência de `define` nos dois specs e os PCs de registro no JAR SHA-exato. [Dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §3. Sem QA físico, hook homologado ou implementação na main.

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
