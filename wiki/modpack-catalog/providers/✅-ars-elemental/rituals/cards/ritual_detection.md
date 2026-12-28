# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_detection`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.DetectionRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de detecção/revelação de monstros. `ID = "ritual_detection"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_detection`. `ArsNouveauRegistry.registerRituals()` PCs 20–27 registra a classe incondicionalmente. `getName()` e `getLangName()` retornam `Detection`. A descrição oficial cita raio 128 e 10 minutos; o bytecode confirma ambos (seção 4).

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–172) começa com guarda `getWorld() != null` (@0–7). Antes de qualquer gate de progresso, chama `ParticleUtil.spawnFallingSkyEffect(...)` (PCs 8–30): partículas ocorrem em todo tick, inclusive quando a condição de progresso falha. O avanço exige `gameTime % 20L == 0` (@40–46) e `!Level.isClientSide()` (@49–55) para `incrementProgress()` (@59–60). O efeito final exige `Level instanceof ServerLevel` (@68–72) e `getProgress() >= 15` (@80–86); ao terminar, `setFinished()` (@168–169).

## 3. Efeitos primários e secundários

Primário: aplicação de `GLOWING` a monstros. `ServerLevel.getEntitiesOfClass(Monster.class, new AABB(tile.getBlockPos()).inflate(128.0d))` (PCs 89–112); para cada `LivingEntity`, `addEffect(new MobEffectInstance(MobEffects.GLOWING, 12000, 0, false, false))` (PCs 143–161). O construtor tem descritor `(Lnet/minecraft/core/Holder;IIZZ)V`: duração 12000 ticks, amplificador 0, `ambient=false`, `visible=false`. Resultado de `addEffect` é descartado (`pop` @164), portanto a ficha registra **tentativa de aplicação**, não aceitação garantida. Secundário: partículas de queda no brazier, independentes do progresso.

## 4. Parâmetros e fórmulas exatas

- Progresso: +1 a cada 20 ticks (`ldc2_w #53 // long 20l` @40–43) no servidor; gatilho de efeito em `progress >= 15` (`bipush 15` @84).
- Raio: `AABB.inflate(128.0d)` (`ldc2_w #79` @106), centrado em `tile.getBlockPos()`, não no jogador.
- Duração do glowing: `sipush 12000` @149 (12000 ticks = 10 min a 20 TPS), amplificador 0, dois flags booleanos `false` @156–157.
- `getSourceCost() = 250` (`sipush 250`, PCs 0–3).
- `getCenterColor()` (PCs 0–49): RGB `(100 + rand.nextInt(155), 50 + rand.nextInt(200), rand.nextInt(250))`.
- Sem `write`/`read` override: `N/A` para persistência própria, justificativa: o progresso é gerenciado pelo host.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `DetectionRitual.tick` → `incrementProgress` → `ServerLevel.getEntitiesOfClass(Monster)` → `LivingEntity.addEffect(GLOWING)` → `setFinished`. São dois ramos temporais distintos: partículas por tick e progresso a cada 20 ticks. Consumidor final do `GLOWING` é o sistema de efeitos do Minecraft; nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative para o efeito, com partículas client-side via `ParticleUtil`. `getProgress()`/`setFinished()` pertencem ao `AbstractRitual`/host. Não há owner/caster, NBT próprio ou sincronização adicional declarada nesta classe. `N/A` para reload/dimensão, com justificativa: sem leitura/escrita de estado na classe.

## 7. Interoperabilidade e design de perks

Pontos observáveis: a cadência de 20 ticks, o limiar 15 de progresso, o raio 128 centrado no brazier, a duração 12000, o filtro `Monster`, a ausência de verificação do retorno de `addEffect` e o custo 250. Um perk não deve recontar monstros nem reaplicar glowing fora da cadência observada. Não há API/evento mutador verificado; `NO_MUTATION`/fail-closed. Potencial conceitual de estender raio/duração não é hook homologado.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.2: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.DetectionRitual`. Segunda leitura corrigiu a assinatura do construtor de `MobEffectInstance` para `(Holder;IIZZ)V` — dois flags booleanos, não três. `NÃO VERIFICADO`: aceitação real de `addEffect`, comportamento de partículas em cliente dedicado, config efetiva. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_detection`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Partículas por tick; progresso 20 ticks; glowing em monstros ao atingir 15. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 128, duração 12000, amplificador 0, custo 250. | Esta ficha, seção 4 |
| Alvo, área, duração | `Monster` em AABB centrada no brazier; glowing por 12000 ticks. | Esta ficha, seções 3–4 |
| Custos e aprendizagem | `getSourceCost=250`; sem XP/Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Ars Elemental detém progresso e efeito; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_detection.json` · `minecraft:crafting_shapeless`. `ars_elemental:yellow_archwood_log` + 2 × `minecraft:spider_eye` + `minecraft:glowstone_dust` + `#c:storage_blocks/source`.
