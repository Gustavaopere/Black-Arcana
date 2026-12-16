# Sandstorm In A Bottle — Sandstorm Dash

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `13/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:sandstorm_in_a_bottle`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga completa (não agachado)
- **Animação de uso**: `UseAnim.CROSSBOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 34–35) E `!entity.isShiftKeyDown()` (bytecode 41–42)
- **Cooldown pós-ativação**: **60 ticks** (3 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 52–68)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 34)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Sandstorm In A Bottle (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Dash teleport do portador
- **Deslocamento**: vetor olhar normalizado × **12.0 blocos** (bytecode 74–110)
- **Posição final**: `entity.getEyePosition().add(lookVec.scale(12.0))` (bytecode 113–118)
- **Teleporte**: `entity.teleportTo(x, y, z)` (bytecode 121–128)
- **Queda**: `entity.fallDistance = 0.0f` (bytecode 131)

### 4.2 Partículas de areia na origem e destino
- **Partícula**: `ParticleTypes.SAND` (bytecode 137–170)
- **Quantidade**: 20 partículas na origem, 20 no destino
- **Condição**: apenas se `level.isClientSide`

### 4.3 Dano em área no destino
- **Raio**: **3.0 blocos** (AABB centrada no destino, bytecode 177–197)
- **Alvos**: todas as `LivingEntity` no raio (exclui o portador)
- **Dano**: **8.0** (float) via `target.hurt(DamageSource.mob(entity), 8.0f)` (bytecode 210–220)
- **Knockback**: vetor do destino para o alvo, força **0.8**, elevação **0.5** (bytecode 223–255)

### 4.4 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 60 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 60 ticks | `bipush 60` (offset 58) |
| Distância do dash | 12.0 blocos | `ldc 12.0f` (offset 80) |
| Raio de dano no destino | 3.0 blocos | `ldc 3.0` (offsets 183, 189) |
| Dano base | 8.0 | `ldc 8.0f` (offset 214) |
| Força do knockback | 0.8 | `ldc 0.8f` (offset 229) |
| Elevação vertical do knockback | 0.5 | `ldc 0.5f` (offset 242) |
| Partícula | `ParticleTypes.SAND` | `getstatic #27` (offset 143) |
| Quantidade de partículas | 20 por posição | `bipush 20` (offset 149) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Sandstorm_In_A_Bottle.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de teleporte**: `LivingEntity.teleportTo(x, y, z)`
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 8.0f)`
- **Consumidor de knockback**: `LivingEntity.knockback(0.8, dx, dz)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 60)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Sandstorm_In_A_Bottle.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–260 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle` — conferido em `scratch/cat-analyses/sandstorm-in-a-bottle.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar teleporte de 12 blocos na direção do olhar + dano em área 3 blocos no destino + partículas `SAND`, ou tag NBT `Cooldown=60`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle` — método `releaseUsing` (linhas 20–260 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/sandstorm-in-a-bottle.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.