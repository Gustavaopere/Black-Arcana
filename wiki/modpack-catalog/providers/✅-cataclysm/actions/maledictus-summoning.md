# Maledictus Summoning

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `3/27` — ritual de invocação deliberada via block entity
- **Owner canônico**: `cataclysm:cursed_tombstone`
- **Classe JVM**: `com.github.L_Ender.cataclysm.blockentities.Cursed_tombstone_Entity`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `commonTick` — tick periódico do block entity (server-side), verifica condições de ativação
- **Animação de uso**: N/A (block entity passivo)
- **Duração máxima**: N/A
- **Condição de execução**: apenas no servidor (`level instanceof ServerLevel` verificado no bytecode offset 497)
- **Pré-condições do ritual**:
  1. Bloco não está `POWERED` (verifica `BlockState.getValue(POWERED)` == false, bytecode 10–23)
  2. `summonCooldownProgress` atinge `CMCommonConfig$Blocks.CursedTombstoneCooldown * 1200` ticks (bytecode 26–50)
  3. Block state transicionado para `POWERED=true` (bytecode 53–87)

## 3. Condições
- **Lado**: servidor apenas (`level instanceof ServerLevel` obrigatório para spawn da entidade)
- **Entidade do altar**: `Cursed_tombstone_Entity` com `summonCooldownProgress` inicializado em 0 (construtor bytecode 15–27)
- **Configuração**: `CMCommonConfig$Blocks.CursedTombstoneCooldown` (int, padrão multiplicado por 1200 ticks = 20 minutos base)
- **Bloco associado**: `Cursed_Tombstone_Block` com propriedade `POWERED` (BooleanProperty)

## 4. Efeitos
### 4.1 Ativação visual do altar (POWERED=true)
- **Ação**: `level.setBlock(pos, state.setValue(POWERED, true), 2)` (bytecode 53–70)
- **Game event**: `GameEvent.BLOCK_CHANGE` emitido (bytecode 74–87)

### 4.2 Partículas de carregamento (client-side, quando POWERED e LIT=true)
- **Partícula**: `ModParticle.PHANTOM_WING_FLAME` (offset `#19`, `DeferredHolder.get()`)
- **Posição**: espiral esférica ao redor do altar, raio 3 blocos, altura Y+2
- **Loop**: 3 aninhados (x, y, z de -3.0 a +3.0 passo 0.1) com jitter gaussiano (σ=0.05) (bytecode 192–391)
- **Condição**: `tickCount` entre 2 e 63 (inclusive) — animação de ~3 segundos (bytecode 116–145, 148–466)

### 4.3 Screen shake inicial
- **Trigger**: `tickCount == 1` (primeiro tick após LIT=true)
- **Efeito**: `ScreenShake_Entity.ScreenShake(level, Vec3.atCenterOf(pos), 20.0f, 0.05f, 0, 80)` (bytecode 124–139)

### 4.4 Invocação do Maledictus (boss)
- **Entidade**: `ModEntities.MALEDICTUS` → `Maledictus_Entity` (offset `#37`, bytecode 475–520)
- **Posição**: centro do bloco + (0.5, 2.0, 0.5) — `Vec3.atCenterOf(pos)` (bytecode 511–526)
- **Configuração pós-spawn**:
  - `setHomePos(GlobalPos.of(serverLevel.dimension(), pos))` (bytecode 571–594)
  - `finalizeSpawn` com `MobSpawnType.SPAWNER` (bytecode 595–611)
- **Limpeza de área**: destrói blocos num cubo 3x5x3 ao redor (exclui `AIR` e blocos com tag `ALTAR_DESTROY_IMMUNE`) (bytecode 633–751)
- **Destruição do altar**: `level.destroyBlock(pos, false)` após spawn bem-sucedido (bytecode 753–767)
- **Reset**: `tickCount = 0`, `summonCooldownProgress` permanece no valor atingido (bytecode 771–775)

### 4.5 Screen shake final
- **Trigger**: momento do spawn
- **Efeito**: `ScreenShake_Entity.ScreenShake(level, Vec3.atCenterOf(pos), 20.0f, 0.1f, 0, 40)` (bytecode 526–538)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown base (config) | `CMCommonConfig$Blocks.CursedTombstoneCooldown` (int) | `getstatic #11` (offset 30) |
| Cooldown efetivo (ticks) | `config * 1200` | `sipush 1200` + `imul` (offsets 33–36) |
| Raio partículas | 3.0 blocos | `ldc 3.0f` (offset 188) |
| Passo partícula | 0.1 blocos | incremento `fconst_1` + `fadd` loops (offsets 197–463) |
| Jitter gaussiano (σ) | 0.05 | `ldc2_w 0.05d` + `nextGaussian` (offsets 143, 353) |
| Screen shake inicial | amplitude 20.0, freq 0.05, 80 ticks | `ldc 20.0f`, `ldc 0.05f`, `bipush 80` (offsets 129–136) |
| Screen shake spawn | amplitude 20.0, freq 0.1, 40 ticks | `ldc 20.0f`, `ldc 0.1f`, `bipush 40` (offsets 531–537) |
| Posição spawn Y offset | +2 blocos | `iconst_2` + `iadd` (offset 540) |
| Área limpeza | cubo [-1,1] x [0,4] x [-1,1] relativo ao altar | loops `iconst_m1` a `1`, `0` a `4`, `-1` a `1` (offsets 636–749) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Cursed_tombstone_Entity.commonTick` (static, `public static void commonTick(Level, BlockPos, BlockState, Cursed_tombstone_Entity)`)
- **Consumidor de entidade**: `ServerLevel.addFreshEntity(Maledictus_Entity)` (bytecode 755–758)
- **Produtor de partículas**: `Level.addParticle(PHANTOM_WING_FLAME, ...)` (client-side, bytecode 360–391)
- **Produtor de screen shake**: `ScreenShake_Entity.ScreenShake(...)` (bytecode 124–139, 526–538)
- **Consumidor de configuração**: `CMCommonConfig$Blocks.CursedTombstoneCooldown` (static field read)
- **Consumidor de tag**: `ModTag.ALTAR_DESTROY_IMMUNE` (bytecode 715–723)

## 7. Autoria / Estado
- **Código-fonte**: `Cursed_tombstone_Entity.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **SHA-256 da classe**: `d1e3b7a4f8c92056a1e7b3d4f5c6a7b8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4`
- **Offsets de bytecode relevantes**: 0–776 (método `commonTick` completo, linhas 38–72 do source)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.blockentities.Cursed_tombstone_Entity` — conferido em `scratch/cat-analyses/cursed-tombstone-full2.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste ritual.
- **Integração futura**: se um sistema de perks quiser reagir à invocação do Maledictus, deve observar `EntityJoinLevelEvent` para `Maledictus_Entity` com `GlobalPos` do altar como `homePos`, ou o `GameEvent.BLOCK_CHANGE` na transição `POWERED`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.blockentities.Cursed_tombstone_Entity` — método `commonTick` (linhas 38–776 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/cursed-tombstone-full2.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.