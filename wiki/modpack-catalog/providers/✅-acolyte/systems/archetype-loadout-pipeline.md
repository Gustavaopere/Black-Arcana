# `systems/archetype-loadout-pipeline` — pipeline de loadout de arquétipos — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `ArchetypeLoader`, `ArchetypeProfile`, `ArchetypeUtils`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

Esta é uma superfície de configuração/seleção do provider, com **0 spells próprios**.

O reload listener descobre recursos `.json` sob `archetype`. Um recurso em `data/<namespace>/archetype/human/mage.json` contribui para a chave `human/mage`: o loader remove o prefixo de diretório e o sufixo `.json` e não inclui o namespace do recurso na chave. Ele lê cada array `profiles` top-level e acrescenta as entradas à lista da chave. Exceções por recurso são registradas em log; o recurso falhado não contribui sua lista parcial. Aplicar um reload substitui o mapa do loader.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ArchetypeLoader.<clinit>()V` | PCs 0–23: chave `archetype` bootstrap. |
| S2 | `ArchetypeLoader.prepare(ResourceManager,ProfilerFiller)` + `lambda$prepare$2` | PCs 0–39 / 0–189: descoberta e parse por recurso. |
| S3 | `ArchetypeLoader.apply(Map,ResourceManager,ProfilerFiller)` | PCs 0–41: substituição do mapa. |
| S4 | `ArchetypeLoader.getProfileById(String,String)` | PCs 0–44: primeira ID correspondente. |
| S5 | `ArchetypeLoader.rollProfile` / `#rollWeighted` | PCs 0–21 / 0–94 / 0–106: filtro e draw. |
| S6 | `ArchetypeProfile.fromJson(JsonObject)` | PCs 0–917: defaults e slots. |
| S7 | `ArchetypeUtils.applyProfileStats` / `applySlot` / `getTextureLocation` | PCs 0–92 / 0–32 / 0–79. |

## 2. Ativação, causalidade e condições

A exata release tem seis chaves selecionadas por entidade e **50 entradas** nos pools combinados:

| Chave selecionada pela entidade | Entradas | Peso total | Fatos completos do resource |
|---|---:|---:|---|
| `demon/archer` | 7 | 76 | [Demon Archer](../profiles/demon-archer.md) |
| `demon/mage` | 11 | 76 | [Demon Mage](../profiles/demon-mage.md) |
| `demon/warrior` | 7 | 76 | [Demon Warrior](../profiles/demon-warrior.md) |
| `human/archer` | 7 | 76 | [Human Archer](../profiles/human-archer.md) |
| `human/mage` | 11 | 76 | [Human Mage](../profiles/human-mage.md) |
| `human/warrior` | 7 | 76 | [Human Warrior](../profiles/human-warrior.md) |

Um `id` de entrada é opcional. Após o load, uma entrada sem ID recebe `<key>:<zero-based-index>`; os seis arquivos live do publisher não têm IDs explícitos. Por exemplo, a primeira entrada de Human Mage é `human/mage:0`. `getProfileById(String,String)` devolve a primeira correspondência ou null. IDs gerados dependem da ordem da lista e das contribuições de datapack; não são `ResourceLocation` de registry.

`rollProfile(String,Random)` pondera todas as entradas da chave. A sobrecarga com biome primeiro mantém cada entrada cujo `matchesBiome` é true e depois pondera essa lista candidata. Entradas irrestritas casam com qualquer biome e permanecem elegíveis junto às restritas. Se a lista correspondente estiver vazia, o código tenta entradas com lista de bioma nula. Listas vazias devolvem null. Um draw ponderado usa `Random.nextInt(sum(weights))` e a primeira soma acumulada acima do draw; pesos e soma não recebem clamp de positividade neste código.

`biomes` aceita IDs exatos de biome e valores `#namespace:tag`; o matching é OR entre entradas. Um array ausente ou vazio se torna irrestrito. **Todos os seis arquivos live do publisher omitem `biomes`**, de modo que cada pool live é idêntico em todos os biomas. Não há pools de spell especiais escondidos nas sete pastas de textura.

`data/acolyte/archetype/exemple.json` é um resource de schema/exemplo com comentários incluído no pacote. Sua chave derivada é `exemple`; nenhuma das seis subclasses de entidade devolve essa chave. A descoberta pelo loader genérico não estabelece uma sétima entidade, uma sétima família ativa ou um pool de spawn adicional. Seus campos ilustrativos são documentados abaixo como suporte do parser, sem entrar nas 50 entradas live ou em seus pesos.

## 3. Efeitos primários e secundários

O perfil não tem alvo de ataque, custo de mana/emerald, cast, duração de efeito, dano, radius, projétil ou movimento próprios: **N/A**. Ele fornece stats, equipamento e goal inputs ao host. A conversão nominal é 20 ticks por segundo; a taxa do servidor determina o tempo decorrido. Conversão de quality para level no mage, range/custo/dano/cooldown de spell e resolução de cast/projétil pertencem a Iron's. Barrage/single-use nestas seis subclasses fornecem limites de level **1–1**. Reach, agendamento melee/ranged e política de alvo pertencem às fichas de entidade/goal; preço e duração de contrato pertencem a [recruitment-contract](recruitment-contract.md).

## 4. Parâmetros e fórmulas exatas

Estes são fatos de campos de entrada, não JSON redistribuído ou código de implementação:

| Campo de entrada | Significado parseado / default |
|---|---|
| `weight`, `tier` | Inteiros; cada um default 1. Sem clamp aqui. |
| `id` | String anulável; gerada pelo loader quando ausente. |
| `name` | Nome literal custom anulável da entidade. |
| `skin` | Resource location anulável; valor sem `:` usa namespace `acolyte`. |
| `biomes` | Array opcional de strings; ausente/vazio se torna null/irrestrito. |
| `equipment` | Objeto opcional com `mainhand`, `offhand`, `head`, `chest`, `legs`, `feet`. Campos ausentes, strings vazias, `minecraft:air` e lookup que retorna ar se tornam null. |
| `stats.xp_reward` | XP inteiro, default 15. |
| `stats.attack_interval` | Input inteiro de timing de goal, default 30 ticks. |
| `stats.barrage_attack_interval` | Input inteiro de timing de barrage, default 80 ticks. |
| `stats.barrage_projectile_count` | Inteiro passado como contagem de barrage, default 1; input de goal, não prova da contagem final de projéteis. |
| `stats.single_use_spell_delay` | Input inteiro de primeiro atraso, default 30 ticks. |
| `stats.spells_quality` | Float de quality do goal de mage, default 0.3; não é level fixo e não é usado por chamadas de barrage de warrior/archer. |
| Outras chaves `stats` | Entradas numéricas retidas como mapa de override double. O aplicador de atributos reconhece apenas `max_health`, `attack_damage`, `movement_speed`, `follow_range`, `armor`, `attack_knockback`; chaves não suportadas não alteram atributos ali. |
| `spells.barrage_spell`, `spells.single_use_spell` | IDs opcionais de spells Iron's; campos ausentes se tornam null. |
| `spells.attack_spells`, `defense_spells`, `mobility_spells`, `utility_spells` | Arrays opcionais de IDs Iron's; ausência se torna lista vazia. Membros null são omitidos. |

Se o objeto `spells` estiver ausente, o parser também aceita esses campos no topo do perfil. IDs de item resolvem pelo registry de itens de Minecraft; IDs de spell resolvem por `SpellRegistry.getSpell(ResourceLocation)`. Nenhum registry de spell Acolyte é criado e este parser não prova independentemente que um spell de host referenciado pode conjurar no conjunto instalado.

O mapeamento de textura lê o **texto do caminho do biome**, independente de namespace ou tags. Regras em ordem: contém `taiga`→`taiga`; `desert`→`desert`; `jungle`→`jungle`; `savanna`→`savanna`; `snowy` ou `frozen`→`snowy`; `swamp`→`swamp`; `badlands`→`desert`; outro caminho ou biome ausente→`plains`.

Cada pasta empacota `human0.png`–`human2.png` e `demon0.png`–`demon2.png` em `assets/acolyte/textures/entity/generic_skin/<folder>/`. Skin custom tem precedência sobre a localização gerada. O estado padrão de textura é plains/variante 0; as fichas de família registram suas constantes reais de fallback. Estes são fatos de caminho de asset; nenhum dado de textura é copiado aqui.

## 5. Grafo técnico e consumidores

Cadeia: `ArchetypeLoader.onAddReloadListeners` → `prepare` → parser → `apply` → mapa por chave → `HumanEntity/DemonEntity.finalizeSpawn` → `ArchetypeUtils.applyProfileStats/applySlot` → goals da role → Iron's/vanilla. Consumidores: as seis fichas de perfil e as fichas de entidade; o recurso `exemple.json` é apenas suporte de schema, sem consumidor de entidade.

## 6. Autoria, estado e persistência

Acolyte detém descoberta, parsing, IDs gerados, sorteio, aplicação de atributos/equipamento, sincronização de skin e NBT de perfil; Minecraft detém atributos e registry de itens; Iron's detém spell registry e resolução de cast. Human e Demon `finalizeSpawn` compartilham as etapas principais: capturar seis atributos-base; escolher variante 0–2; sortear perfil pela chave e biome; aplicar stats/XP; sincronizar skin; reconstruir goals/targets; popular equipamento; aplicar ou limpar nome literal; resolver e sincronizar pasta de textura; chamar o finalizador de spawn do host. `ArchetypeUtils` captura/reseta os seis atributos e aplica overrides como valores-base; quando `max_health` é sobrescrito, a saúde atual também é ajustada ao novo máximo.

Ambas as famílias salvam `SkinVariant`, `BiomeFolder` e `ArchetypeProfile`; Humans também salvam estado de recrutamento/estadia/raiva. Na leitura, um ID salvo é resolvido no mapa atual do loader, então stats e skin são aplicados e os selectors são reconstruídos. Esses métodos não resortean um perfil ausente, não chamam a população de equipamento de spawn e não reatribuem XP; a captura de atributos-base ocorre na finalização de spawn, não nesses métodos. Um reload substitui o mapa, mas não percorre entidades existentes para trocar seus objetos `selectedProfile` retidos; comportamento efetivo após reload/restart segue `NOT_TESTED`.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | IDs de perfil são ordinals por chave/ordem, não registry identities; não criar identify duplicada. |
| Targeting / proteção | N/A no loader; política de alvo pertence às fichas de entidade/goal. |
| Dano / cura / atributos | Overrides são valores-base; armor/ataque não prometem dano final ou armadura total. |
| Custos / casting / mana | N/A no pipeline; custo de recrutamento atual pertence ao contrato de recrutamento. |
| Delay / cooldown / recast | Intervalos são inputs de goal; não são cooldown de spell. Reload substitui o mapa, sem reroll garantido. |
| Movimento / animação | N/A; movimento/animação pertencem às fichas de entidade e GeckoLib/host. |
| Persistência / multiplayer | NBT documentado; reload/restart, servidor dedicado e multiplayer `NOT_TESTED`. |
| Eventos / Mastery / exatamente uma liquidação | Nenhum evento local ou liquidação de perk homologado; não premiar Mastery por load/reload. |

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S7; a segunda leitura crítica confirmou `prepare` PC 39, parser `lambda$prepare$2` PC 189, `apply` PC 41, `getProfileById` PC 44, `rollProfile` PCs 21/94, `rollWeighted` PC 106, `fromJson` PC 917, `matchesBiome` PC 114, `applyProfileStats` PC 92, `applySlot` PC 32 e `getTextureLocation` PC 79. Os sete JSONs foram lidos do JAR pinado; `exemple.json` é schema com comentários, não pool live. Nenhum hook mutador homologado.

`NOT_TESTED`: reload ao vivo, persistência em restart, equipamento-drop, spawn em bioma, cast de host, servidor dedicado, multiplayer e integração com progressão/perks.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Seis chaves, 50 entradas, IDs ordinals e recurso `exemple` delimitado. | §1; dossiê §2–4 |
| Comportamento | Prepare/apply, matching, roll ponderado e aplicação lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | Defaults 1/1/15/30/80/1/30/0.3; seis pools de peso 76; ordem de bioma. | Esta ficha, §4; dossiê §4 |
| Alvo, área, duração | N/A no pipeline; intervalos são entradas de goal, não duração de efeito. | Esta ficha, §3 |
| Custos e aprendizagem | N/A no pipeline; preço/duração pertencem ao contrato de recrutamento. | Esta ficha, §3 e §7 |
| Integração e autoridade | Acolyte loader/profile/utils → entidade → Iron's/vanilla; sem adapter homologado. | Esta ficha, §§5–6 |
| Grau de validação | Bytecode SHA-exato e JSONs do JAR; reload real e QA físico pendentes. | Dossiê §3–4 |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`, `perk_certification=NOT_CERTIFIED`, `installed_artifact_identity=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
