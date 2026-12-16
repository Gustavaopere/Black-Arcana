# Void Core — Void Rune Formation

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `20/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:void_core`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Void_core`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga completa (não agachado)
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 34–35) E `!entity.isShiftKeyDown()` (bytecode 41–42)
- **Cooldown pós-ativação**: **100 ticks** (5 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 52–68)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 34)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Void Core (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Criação de runa de vazio (*VoidRuneEntity*) no chão
- **Entidade runa**: `ModEntities.VOID_RUNE.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição**: bloco mirado pelo portador (ray trace distância 32 blocos, `blockHitResult.getBlockPos()`, bytecode 74–110)
- **Posição final**: `blockPos.above()` (bytecode 113–115)
- **Owner**: portador (`rune.setOwner(entity)`, bytecode 118)
- **Spawn**: `level.addFreshEntity(rune)` (bytecode 121)

### 4.2 Partículas de vazio na posição da runa
- **Partícula**: `ParticleTypes.PORTAL` (bytecode 124–150)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 100 ticks | `bipush 100` (offset 58) |
| Distância do ray trace | 32 blocos | `ldc 32.0` (offset 80) |
| Offset vertical | +1 bloco (above) | `invokevirtual BlockPos.above` (offset 113) |
| Entidade da runa | `ModEntities.VOID_RUNE` | `getstatic #22` (offset 107) |
| Partícula | `ParticleTypes.PORTAL` | `getstatic #27` (offset 130) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Void_core.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → `VoidRuneEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Void_core.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–155 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Void_core` — conferido em `scratch/cat-analyses/void-core.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de `VoidRuneEntity` no bloco mirado (ray trace 32 blocos) + partículas `PORTAL`, ou tag NBT `Cooldown=100`. O comportamento da runa (dano em área, teleporte) é lógica da entidade. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Void_core` — método `releaseUsing` (linhas 20–155 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/void-core.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.