# Ars Elemental 0.7.12.1 — `ars_elemental:ritual_pollination`

Status: `✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / ⛔ HOOK MUTADOR NÃO VERIFICADO / ⚠️ QA FÍSICO NÃO TESTADO`

- Provider: **Ars Elemental** (`ars_elemental`)
- Versão: `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- [Origem e reprodução](../../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Rituais](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) · [inventário RITUALS.md](../../RITUALS.md). Classe sem alteração binária em relação a 0.7.11.3.
- Classe: `alexthw.ars_elemental.common.rituals.PollinationRitual extends AbstractRitual`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Ritual de aceleração de polinização. `ID = "ritual_pollination"` em `<clinit>()` PCs 0–5; `getRegistryName()` → `ArsElemental.prefix(ID)` (PCs 0–6), isto é, `ars_elemental:ritual_pollination`. `ArsNouveauRegistry.registerRituals()` PCs 50–57 registra a classe incondicionalmente. `getLangName()` = `Pollination`. A descrição oficial fala em acelerar coleta de néctar de abelhas errantes e não acelerar mel em colmeias; o bytecode acessa somente `Bee` e seu `BeePollinateGoal`.

## 2. Ativação, causalidade e condições

`tick()` (PCs 0–186) exige `Level instanceof ServerLevel` (@5–9), `gameTime % (long)getBackoff() == 0` (@17–29) e `tile != null` (@32–36). `getBackoff() = 60 + backoff` (PCs 0–7), com `backoff=0` no construtor (@4–6); período inicial 60 ticks e 160 ticks em ociosidade. Busca `ServerLevel.getEntitiesOfClass(Bee.class, new AABB(tile.getBlockPos()).inflate(15.0d))` (PCs 39–65). Para cada abelha, só processa se `beePollinateGoal.isPollinating() == true` (@103–111).

## 3. Efeitos primários e secundários

Primário: incremento do contador interno da abelha — `beePollinateGoal.successfulPollinatingTicks += 100` (PCs 132–144). Não há setter de velocidade nem acesso a colmeias. Secundário: `setNeedsSource(true)` por abelha polinizando cuja flag local seja `true` (PCs 147–153). A flag é acumulada com `!bee.hasNectar()` (PCs 114–131): se qualquer abelha elegível está sem néctar, o sinalizador de Source é ligado. Ao fim do loop, o backoff é reajustado (seção 4). Nenhum dano, cura ou movimento é aplicado por esta classe.

## 4. Parâmetros e fórmulas exatas

- `getBackoff() = 60 + backoff` (`bipush 60` @124, `iadd` @127).
- Raio: `AABB.inflate(15.0d)` (`ldc2_w #48` @63).
- Incremento: `successfulPollinatingTicks += 100` (`bipush 100` @141).
- Backoff final: `setBackoff(100)` se `bees.isEmpty() && flag == false` (PCs 159–175), senão `setBackoff(0)` (PCs 181–183). Resultado: 160 ticks em ociosidade, 60 ticks quando há abelhas ativas ou néctar pendente.
- Persistência: `write` → `CompoundTag.putInt("backoff", backoff)` (PCs 6–16); `read` → `backoff = getInt("backoff")` (PCs 6–16).
- `getSourceCost() = 10` (`bipush 10`, PCs 0–2). Valores são constantes declaradas, não config medida.

## 5. Grafo técnico e consumidores

Produtor: `registerRituals` → `PollinationRitual.tick` → `getEntitiesOfClass(Bee)` → `BeePollinateGoal.successfulPollinatingTicks` → `setNeedsSource`/`setBackoff`. Estado persistido em NBT sob a chave `backoff`. Consumidor final do contador é o `BeePollinateGoal` da abelha (host/vanilla), não inspecionado além do campo; nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Autor Alexthw; execução server-authoritative. `backoff` é o único campo próprio e sobrevive a reload via NBT (`"backoff"`). `beePollinateGoal.successfulPollinatingTicks` é estado da entidade, não do ritual, e não é gravado por esta classe. `N/A` para owner/caster alvo persistido, com justificativa: o ritual afeta abelhas na área sem vínculo de caster; `NÃO VERIFICADO` para comportamento de `BeePollinateGoal` em detalhe.

## 7. Interoperabilidade e design de perks

Pontos observáveis: a fórmula `60 + backoff`, o raio 15, o incremento de 100 ticks no goal, a flag de néctar, o reajuste de backoff e a chave NBT. Um perk não deve acelerar polinização fora desse campo nem duplicar o sinalizador de Source. Não há API/evento mutador verificado; `NO_MUTATION`/fail-closed. Candidatos a intervenção são apenas pontos observáveis, não hooks homologados.

## 8. Validação e pendências

Comandos e PCs no [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §1–3.3: `javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.rituals.PollinationRitual`. Segunda leitura confirmou a acumulação da flag local e o `setNeedsSource` dentro do loop. `NÃO VERIFICADO`: semântica completa de `BeePollinateGoal`, produção de mel em colmeias, configs efetivas. `NOT_TESTED`: boot, Survival, QA física. Sem hook homologado, implementação na main ou homologação de perk.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID `ars_elemental:ritual_pollination`, classe e registro incondicional no JAR SHA-exato. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Tick por backoff; incremento de 100 em abelhas polinizando; flag de néctar. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Raio 15, base 60, backoff 100 em ociosidade, incremento 100. | Esta ficha, seção 4 |
| Alvo, área, duração | `Bee` em AABB raio 15; duração N/A (contador do goal, não buff). | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `getSourceCost=10` e `setNeedsSource` por abelha elegível; sem XP/Mastery. | Esta ficha, seções 3–4 |
| Integração e autoridade | Ars Elemental/Minecraft detêm o goal da abelha; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, goal e QA pendentes. | [dossiê](../../EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

### Obtenção da tábua

`data/ars_elemental/recipe/ritual_pollination.json` · `minecraft:crafting_shapeless`. `ars_nouveau:green_archwood_log` + 2 × `minecraft:honeycomb` + 2 × `#minecraft:flowers` + `ars_nouveau:earth_essence`.
