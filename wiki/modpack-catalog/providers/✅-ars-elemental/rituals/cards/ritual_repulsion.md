# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_repulsion`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.RepulsionRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de repulsão de criaturas. `ID = "ritual_repulsion"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_repulsion`. `ArsNouveauRegistry.registerRituals()` PCs 30–37 registra a classe incondicionalmente. `getName()`/`getLangName()` = `Repulsion`. A descrição oficial cita raio 15, augment com osso para "apenas mortos-vivos" e exclusão de players/bosses; o bytecode confirma parcialmente esse contrato (seção 4).

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–197) calcula `boolean hasBone = didConsumeItem(Items.BONE)` (PCs 0–7) antes de qualquer gate. Depois exige `Level instanceof ServerLevel` (@13–17), `gameTime % getBackoff() == 0` (@25–37) e `tile != null` (@40–44). `getBackoff() = 20 + backoff` (PCs 0–7), com `backoff=0` no construtor; período base 20 ticks e 80 ticks em ociosidade. O predicado de seleção é escolhido conforme `hasBone` (PCs 70–87).

## 3. Efeitos primários e secundários

Primário: aplicação de `PosCarryMEI(ModPotions.REPEL, 200, 0, true, true, getPos())` a cada entidade elegível (PCs 129–151), via `LivingEntity.addEffect(...)` (@151). O construtor `(Holder;IIZZBlockPos)` carrega: potion `REPEL`, duração 200 ticks, amplificador 0, `ambient=true`, `visible=true` e a posição do ritual. **Tentativa de efeito**: o retorno de `addEffect` é gravado em `accepted` (@154) e, se `true`, dispara `setNeedsSource(true)` (@156–163); a aceitação real pelo MobEffect não é verificada aqui. Secundário: reajuste de backoff ao fim do ciclo (seção 4). Consumidor do efeito: `RepelEffect.applyEffectTick` exige `PosCarryMEI`, itera `getAllOrigins()` e aplica `repel(entity, origin)` quando `distance < 15`, com vetor `(entity - origin).normalize().scale(0.5)` e `hurtMarked=true`; `shouldApplyEffectTickThisTick` retorna `true`.

## 4. Parâmetros e fórmulas exatas

- `getBackoff() = 20 + backoff` (`bipush 20` @132). Raio `AABB.inflate(15.0d)` (`ldc2_w #58` @67).
- **Com osso:** `lambda$tick$0(LivingEntity)` (PCs 0–10) = `entity.getType().is(EntityTypeTags.UNDEAD)` — sem guarda explícita de `Player` ou `Tags.EntityTypes.BOSSES`. Divergência documentada em relação à descrição "won't work on player and bosses"; o bytecode é a autoridade.
- **Sem osso:** `lambda$tick$1(LivingEntity)` (PCs 0–25) = `!(entity instanceof Player) && !entity.getType().is(Tags.EntityTypes.BOSSES)`.
- `canConsumeItem` aceita `Items.BONE` por igualdade de `Item` (`if_acmpne`, PCs 0–15).
- **Detalhe de implementação:** `accepted` é sobrescrito a cada iteração (`istore 4` @154), não acumulado com OR. `setNeedsSource` é chamado por aceitação individual; o backoff final usa apenas o **último** valor.
- Backoff final: `setBackoff(60)` se lista vazia **e** último `accepted == false` (PCs 169–186), senão `setBackoff(0)` (@192–194).
- Persistência: `write`/`read` de `"backoff"` (PCs 6–16 em ambos). `getSourceCost() = 10` (`bipush 10`, PCs 0–2).

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `RepulsionRitual.tick` → `PosCarryMEI(REPEL, ...)` → `LivingEntity.addEffect` → `setNeedsSource`/`setBackoff`. Cadeia do efeito: `ModPotions.REPEL` → `RepelEffect.applyEffectTick` → `getAllOrigins()` → `repel(entity, origin)` → `setDeltaMovement`/`hurtMarked`. Tags consumidas: `EntityTypeTags.UNDEAD` e `Tags.EntityTypes.BOSSES`. Nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative. `backoff` é o único campo do ritual e é persistido em NBT (`"backoff"`). A posição é carregada dentro do `PosCarryMEI` e usada pelo efeito como origem da repulsão; não há owner/caster persistido. `N/A` para sincronização própria, com justificativa: o efeito viaja como `MobEffectInstance` pelo sistema vanilla. `NÃO VERIFICADO` para o corpo de `PosCarryMEI` e de `RepelEffect.repel` além dos callsites citados.

## 7. Interoperabilidade e design de perks

Pontos observáveis: o augment de osso e seu predicado divergente, os filtros UNDEAD/BOSSES, o raio 15, a tupla `(REPEL, 200, 0, true, true, pos)`, a sobrescrita de `accepted`, o reajuste de backoff e a chave NBT. Um perk não deve duplicar o efeito nem presumir proteção de players no ramo com osso. Não há API/evento mutador verificado; `NO_MUTATION`/fail-closed. Candidatos a intervenção são pontos observáveis, não hooks homologados.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.4: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.RepulsionRitual` e `...mob_effects.RepelEffect`. Segunda leitura confirmou a ausência de guarda de Player/Boss no predicado com osso e a sobrescrita da variável `accepted`. `NÃO VERIFICADO`: conteúdo das tags, corpo de `PosCarryMEI`, aceitação real de `addEffect`, config efetiva. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_repulsion`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Dois predicados por augment; aplicação de `PosCarryMEI(REPEL,...)`; consumo de `accepted`. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 15, base 20/80 ticks, potion 200 ticks/amp 0, backoff 60 em ociosidade. | Esta ficha, seção 4 |
| Alvo, área, duração | `LivingEntity` filtrada por UNDEAD ou não-Player/não-BOSS; efeito 200 ticks. | Esta ficha, seções 3–4 |
| Custos e aprendizagem | `getSourceCost=10` e `setNeedsSource` por aceitação; sem XP/Mastery. | Esta ficha, seções 3–4 |
| Integração e autoridade | Ars Elemental detém efeito e Source; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; tags, efeito e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_repulsion.json` · `minecraft:crafting_shapeless`. `ars_elemental:yellow_archwood_log` + 2 × `ars_nouveau:air_essence` + `minecraft:piston`.
