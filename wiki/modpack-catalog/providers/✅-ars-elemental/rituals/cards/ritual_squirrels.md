# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_squirrels`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.SquirrelRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de reforço de mobilidade para Starbuncles. `ID = "ritual_squirrels"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_squirrels`. `ArsNouveauRegistry.registerRituals()` PCs 0–7 registra a classe incondicionalmente. `getLangName()` = `Fast Squirrels`. A descrição oficial cita refresh "a cada 30 segundos" em raio 15, com gold block para 30; o bytecode mostra que o período vem de config (seção 4) e que o raio é multiplicado (seção 2).

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–179) calcula primeiro `multiplier = didConsumeItem(Items.GOLD_BLOCK) ? 2 : 1` (PCs 0–15). Exige três gates: `Level instanceof ServerLevel` (@21–25), `gameTime % (long)ConfigHandler$Common.SQUIRREL_REFRESH_RATE.get() == 0` (@33–55) e `tile != null` (@56–60). A busca é `ServerLevel.getEntitiesOfClass(Starbuncle.class, new AABB(tile.getBlockPos()).inflate((double)(15 * multiplier)))` (PCs 63–91). `canConsumeItem(ItemStack)` (PCs 0–27) aceita gold block **somente** quando `getConsumedItems().isEmpty()`; uma vez consumido um item, aceitações posteriores de gold block são recusadas.

## 3. Efeitos primários e secundários

Para cada `Starbuncle` não nulo (@122–124), aplica dois efeitos: `MobEffectInstance(MOVEMENT_SPEED, 2400, 1, false, false)` (PCs 127–145) e `MobEffectInstance(JUMP, 2400, 0, false, false)` (PCs 149–167). O descritor é `(Lnet/minecraft/core/Holder;IIZZ)V`: duração 2400 ticks, amplificador 1 para velocidade e 0 para pulo, `ambient=false`, `visible=false`. Os retornos de `addEffect` são descartados (`pop` @148/@170): a ficha registra **tentativa de aplicação**, não aceitação garantida. `setNeedsSource(true)` (PCs 171–173) é executado uma vez por iteração do loop, inclusive no desvio `ifnull 171` quando o elemento da lista é nulo; é sinalizador de necessidade de Source, não cobrança por instância. Nenhum dano, movimento direto ou alteração de mundo é aplicada por esta classe.

## 4. Parâmetros e fórmulas exatas

- Multiplicador de raio: `didConsumeItem(Items.GOLD_BLOCK) ? 2 : 1` (PCs 0–15). AABB inflada por `15 * multiplier` (`bipush 15` @80, `imul` @83, `i2d` @84) → 15 ou 30 blocks.
- Período: `gameTime % SQUIRREL_REFRESH_RATE.get() == 0`. A config é declarada em `ConfigHandler$Common` como `defineInRange("squirrelRefreshRate", 600, 1, 2147483647)`: **default 600 ticks**, mínimo 1, máximo 2147483647. O texto "30 segundos" corresponde apenas ao default a 20 TPS; nenhum valor de config efetiva foi lido em runtime.
- Efeitos: `MOVEMENT_SPEED(2400, 1, false, false)` e `JUMP(2400, 0, false, false)` — 2400 ticks = 2 min a 20 TPS.
- `getSourceCost() = 150` (`sipush 150`, PCs 0–3).
- `getCenterColor()` (PCs 0–47): RGB `(150 + rand.nextInt(105), 50 + rand.nextInt(100), rand.nextInt(25))`.
- Sem `write`/`read` override: `N/A` para persistência própria, justificativa: nenhum campo próprio além do `ID` estático; o augment depende dos itens consumidos gerenciados pelo host.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `SquirrelRitual` → `tick` → `ServerLevel.getEntitiesOfClass(Starbuncle)` → `Starbuncle.addEffect(MOVEMENT_SPEED/JUMP)` → `setNeedsSource`. Augment: `didConsumeItem` + `canConsumeItem` (GOLD_BLOCK, apenas com lista de consumidos vazia). Config: `ConfigHandler$Common.SQUIRREL_REFRESH_RATE` (IntValue). Consumidor final dos efeitos é o sistema de `MobEffect` da entidade/host, não inspecionado além do callsite; nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative. `multiplier` é variável local recalculada a cada tick a partir dos itens consumidos. Não há owner/caster, NBT próprio, sincronização adicional ou lifecycle de entidade declarado nesta classe. `N/A` para reload/dimensão, com justificativa: a classe não grava nem lê estado e não cria entidades. `NÃO VERIFICADO` para o valor efetivo da config em uma instância real.

## 7. Interoperabilidade e design de perks

Pontos observáveis: o gate de gold block com `getConsumedItems().isEmpty()`, o multiplicador 2 do raio, a leitura de `SQUIRREL_REFRESH_RATE`, o par `(2400,1)`/`(2400,0)`, o descarte do retorno de `addEffect` e o custo 150. Um perk não deve recontar Starbuncles fora da cadência configurada nem assumir que o buff foi aceito. Não foi verificado setter externo de raio, de config ou de custo; `NO_MUTATION`/fail-closed. Potencial conceitual de alterar duração ou refresh não é hook homologado.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.5: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.SquirrelRitual` e `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.ConfigHandler$Common` para o `defineInRange`. Segunda leitura confirmou a posição de `setNeedsSource` dentro do loop e a assinatura `(Holder;IIZZ)V`. `NÃO VERIFICADO`: valor efetivo de `squirrelRefreshRate`, aceitação real de `addEffect`, comportamento de `Starbuncle` em detalhe. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_squirrels`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Buff duplo em Starbuncles por cadência de config; augment de gold block. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 15/30, refresh default 600 (min 1), 2400 ticks, amp 1/0, custo 150. | Esta ficha, seção 4 |
| Alvo, área, duração | `Starbuncle` em AABB raio 15 ou 30; efeitos por 2400 ticks. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `getSourceCost=150` e `setNeedsSource` por iteração; sem XP/Mastery. | Esta ficha, seções 3–4 |
| Integração e autoridade | Ars Elemental detém efeitos e Source; config é boundary declarado, não hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; config efetiva e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_squirrels.json` · `minecraft:crafting_shapeless`. `ars_elemental:yellow_archwood_log` + `ars_nouveau:starbuncle_shards` + `minecraft:sugar` + `minecraft:rabbit_foot`.
