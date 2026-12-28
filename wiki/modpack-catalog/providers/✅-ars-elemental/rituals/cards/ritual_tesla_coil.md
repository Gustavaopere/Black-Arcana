# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_tesla_coil`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.TeslaRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de invocação de relâmpagos sobre entidades próximas. `ID = "ritual_tesla_coil"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_tesla_coil`. `ArsNouveauRegistry.registerRituals()` PCs 10–17 registra a classe incondicionalmente. `getLangName()` = `Zapping`. A descrição oficial cita cubo 11×7×11 e que players são atingidos com Air Essence; o bytecode confirma ambos (seções 2 e 4).

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–192) exige `Level instanceof ServerLevel` (@5–9), `gameTime % 100L == 0` (@17–27) e `tile != null` (@30–34). Em seguida escolhe o predicado conforme `didConsumeItem(ItemsRegistry.AIR_ESSENCE)` (@37–60). A busca é `ServerLevel.getEntitiesOfClass(LivingEntity.class, new AABB(tile.getBlockPos()).inflate(5.0d, 3.0d, 5.0d), predicate)` (PCs 61–93). O cubo resultante tem 11×7×11 blocos centrados no brazier, coerente com a descrição. Não há guarda `isClientSide` isolada: o `instanceof ServerLevel` restringe ao servidor.

## 3. Efeitos primários e secundários

Para cada `LivingEntity` retornada, cria `new LightningEntity(ModEntities.LIGHTNING_ENTITY.get(), serverLevel)` (PCs 132–149), posiciona em `entity.position()` via `setPos(x, y, z)` (@151–168), chama `setCause((ServerPlayer)null)` (@171–174) e registra com `ServerLevel.addFreshEntity(...)` (@177–180). O retorno booleano de `addFreshEntity` é descartado (`pop` @183); `setNeedsSource(true)` é chamado por entidade (@184–186), como sinalizador de necessidade de Source. **Fronteira causal:** este ritual não configura `amps`, `ampScalar`, `wetBonus`, `extendTimes`, `setVisualOnly` ou dano; apenas posição e causa nula. O comportamento de dano pertence a `com.hollingsworth.arsnouveau.common.entity.LightningEntity` do host (artefato SHA-256 `f2cf7ea99cf4cb3db1aa4e02c9ef3cdcaff6ee65eb992f7b560e99741c0b904`), não verificado além das assinaturas citadas neste lote. Nenhum dano é atribuído por esta ficha ao ritual além da criação da entidade de raio.

## 4. Parâmetros e fórmulas exatas

- Cadência: `gameTime % 100L == 0` (`ldc2_w #23 // long 100l` @21–24) → 100 ticks (5 s a 20 TPS).
- Geometria: `AABB.inflate(5.0d, 3.0d, 5.0d)` (`ldc2_w #57` @78, `#59` @84, `#57` @86) → cubo 11×7×11 centrado em `tile.getBlockPos()`.
- **Com Air Essence:** `lambda$tick$0(LivingEntity)` (PCs 0–1) retorna sempre `true` — players e quaisquer outras entidades vivas são alvos.
- **Sem Air Essence:** `lambda$tick$1(LivingEntity)` (PCs 0–12) = `!(entity instanceof Player)` — players são excluídos; não há filtro de bosses.
- `canConsumeItem(ItemStack)` (PCs 0–18) compara por identidade `stack.getItem() == ItemsRegistry.AIR_ESSENCE.get()` (`if_acmpne` @10).
- `getSourceCost() = 500` (`sipush 500`, PCs 0–3).
- `getCenterColor()` (PCs 0–48): RGB `(100 + rand.nextInt(155), 50 + rand.nextInt(200), rand.nextInt(25))`.
- Sem `write`/`read` override: `N/A` para persistência própria, justificativa: nenhum campo próprio além do `ID` estático; o augment depende dos itens consumidos gerenciados pelo host.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `TeslaRitual.tick` → seleção de predicado → `ServerLevel.getEntitiesOfClass(LivingEntity)` → `LightningEntity.<init>` → `setPos`/`setCause(null)` → `ServerLevel.addFreshEntity` → `setNeedsSource`. Augment: `didConsumeItem` + `canConsumeItem` (AIR_ESSENCE). Consumidor final: o `LightningEntity` do host e seu sistema de dano, não auditado além da criação; nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative. Cada entidade elegível gera uma instância separada de `LightningEntity` com causa nula (`setCause(null)`), portanto a ficha **não** atribui dano a um `ServerPlayer` específico. `addFreshEntity` é o único ponto de inserção no mundo observado; seu resultado não é verificado pela classe. Não há owner/caster persistido, NBT próprio ou sincronização adicional declarada. `N/A` para reload/dimensão, com justificativa: a classe não grava nem lê estado. `NÃO VERIFICADO` para dano real, duração visual e efeitos colaterais do `LightningEntity`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: a cadência de 100 ticks, o cubo `(5,3,5)`, os dois predicados (sempre-true com Air Essence; `!Player` sem), `setCause(null)` e o custo 500. Um perk não deve assumir que o ritual controla dano ou que o augment protege players; a autoridade de dano é do host. Não foi verificado setter externo de raio, cadência, predicado ou dano; `NO_MUTATION`/fail-closed. Hipótese de ajustar geometria ou cadência é apenas ponto observável, não hook homologado.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.6: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.TeslaRitual` e, no JAR do host, `javap -classpath $host -p -s com.hollingsworth.arsnouveau.common.entity.LightningEntity` para as assinaturas. Segunda leitura confirmou `lambda$tick$0` como constante `true` e a ausência de chamadas de configuração de dano. `NÃO VERIFICADO`: conteúdo/campo do `LightningEntity`, aceitação de `addFreshEntity`, sincronização, config efetiva. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_tesla_coil`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Relâmpagos por ticks em `LivingEntity`; dois predicados por augment; causa nula. | Esta ficha, seções 2–3 |
| Parâmetros e escala | 100 ticks, cubo 11×7×11, custo 500; sem parâmetros de dano no ritual. | Esta ficha, seção 4 |
| Alvo, área, duração | `LivingEntity` em cubo `(5,3,5)`; duração pertence ao `LightningEntity` do host. | Esta ficha, seções 3–4 |
| Custos e aprendizagem | `getSourceCost=500` e `setNeedsSource` por entidade; sem XP/Mastery. | Esta ficha, seções 3–4 |
| Integração e autoridade | Dano e entidade pertencem ao host; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; dano do host e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_tesla_coil.json` · `minecraft:crafting_shapeless`. `ars_elemental:yellow_archwood_log` + `ars_nouveau:air_essence` + 2 × `#c:gems/diamond` + `minecraft:lightning_rod` + `#c:storage_blocks/source`.
