# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_attraction`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.AttractionRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de atração de entidades. `ID = "ritual_attraction"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_attraction`. `ArsNouveauRegistry.registerRituals()` PCs 40–47 registra a classe incondicionalmente. `getLangName()` = `Attraction`. A descrição oficial cita raio 8, Earth Essence para augment e exclusão de players/bosses; o bytecode confirma raio e augment, e filtra por tag (seção 4).

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–135) exige três gates: `Level instanceof ServerLevel` (@5–9), `gameTime % 10L == 0` (@17–27) e `tile != null` (@30–34). Só então executa `getEntitiesOfClass(Entity.class, AABB(tile.getBlockPos()).inflate((double)getRadius()), filter)` (PCs 37–70). Não há guarda `isClientSide` explícita: o `instanceof ServerLevel` já restringe ao servidor. Cada iteração do loop de entidades (PCs 78–209) reavalia as condições internas descritas na seção 3.

## 3. Efeitos primários e secundários

Primário: alteração de `deltaMovement` das entidades elegíveis. Para cada entidade não nula (@98) com `getPos() != null` (@103–107) e distância `>= 1.0` ao brazier (PCs 110–168), aplica `setDeltaMovement((getDeltaMovement() + (pos - entityPos).normalize()).scale(0.30000001192092896d))` (PCs 174–195) e marca `hurtMarked = true` (@198–201). Entidades a menos de 1 bloco são ignoradas (`goto 78` @171). Secundário: `setNeedsSource(true)` em @204–206, alcançado após cada entidade com distância ≥ 1 e também pelos desvios `ifnull` @98/@107 (entidade ou pos nula). Não é cobrança por entidade; é sinalização de que o ciclo precisa de Source. Nenhum dano é aplicado por esta classe.

## 4. Parâmetros e fórmulas exatas

- `getRadius() = 8 + itemConsumedCount(this::canConsumeItem)` (PCs 0–13): `bipush 8` @0, `invokedynamic #11` @4, `itemConsumedCount` @9, `iadd` @12. Cada Earth Essence soma **1** ao raio.
- `canConsumeItem` (PCs 0–10): `stack.is(ItemsRegistry.EARTH_ESSENCE.asItem())`.
- Filtro `lambda$tick$0(Entity)` (PCs 0–18): `!entity.getType().is(ModRegistry.ATTRACT_BLACKLIST)`. A tag é a condição executada; a descrição menciona players/bosses, mas o conteúdo efetivo da tag em datapack não foi verificado.
- Fator de movimento: `0.30000001192092896d` (`ldc2_w #121` @189), aplicado após `normalize()` e soma ao delta atual.
- `getSourceCost() = 10` (`bipush 10`, PCs 0–2). Sem `write`/`read` override: `N/A` para persistência própria, justificativa: nenhum estado além dos herdados.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `AttractionRitual` → `tick` → `ServerLevel.getEntitiesOfClass` → `Entity.setDeltaMovement`/`hurtMarked` → `setNeedsSource`. Parâmetro do augment: `itemConsumedCount` + `canConsumeItem` (EARTH_ESSENCE). Filtro: `ModRegistry.ATTRACT_BLACKLIST` (TagKey de `EntityType`). Consumidor final do movimento é o próprio motor de entidade do Minecraft; nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative. A atribuição do movimento é feita diretamente na entidade, sem caster/target persistido, sem NBT próprio e sem sincronização adicional declarada. `hurtMarked=true` força o envio de movimento pelo motor vanilla; isso é efeito observável do bytecode, não QA de rede. `N/A` para reload/dimensão próprios, com justificativa: a classe não grava nem lê estado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: o raio `8 + n` e o `canConsumeItem` de Earth Essence, a tag de blacklist, a cadência de 10 ticks, o fator `0.30000001192092896`, o gate de distância ≥ 1 e o custo 10. Um perk que ampliasse o raio aumentaria o volume de scan por ciclo e o número de entidades afetadas. Não foi verificado setter externo de raio, de blacklist ou de custo; `NO_MUTATION`/fail-closed. Potencial conceitual não é hook homologado.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.1, incluindo `javap -v` para a resolução de `InvokeDynamic #0=canConsumeItem` e `#1=lambda$tick$0`. Segunda leitura confirmou a posição exata de `setNeedsSource` (@204–206) e o fator de escala. `NÃO VERIFICADO`: conteúdo da tag `ATTRACT_BLACKLIST`, comportamento de `hurtMarked` em rede, config efetiva. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_attraction`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Tick em ServerLevel a cada 10 ticks; atração por vetor normalizado; blacklist por tag. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 8 + Earth Essence, fator 0.30000001192092896, distância ≥ 1. | Esta ficha, seção 4 |
| Alvo, área, duração | AABB inflada pelo raio; N/A para duração própria (tick contínuo). | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `getSourceCost=10` e `setNeedsSource` por ciclo; sem XP/Mastery. | Esta ficha, seções 3–4 |
| Integração e autoridade | Ars Elemental detém movimento e Source; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, tag e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_attraction.json` · `minecraft:crafting_shapeless`. `ars_nouveau:green_archwood_log` + 2 × `#c:ingots/iron` + `ars_nouveau:earth_essence`.
