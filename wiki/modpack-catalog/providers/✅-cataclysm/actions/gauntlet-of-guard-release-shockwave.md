# Gauntlet of Guard — Release Shockwave

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `4/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_guard`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga (qualquer duração)
- **Animação de uso**: `UseAnim.BLOCK` (herdada)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 105–106)
- **Cooldown pós-ativação**: **100 ticks** (5 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 113–129)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 105)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Gauntlet of Guard (parâmetro `stack`)

## 4. Efeitos
### 4.1 Shockwave radial — dano + knockback
- **Alvo**: todas as `LivingEntity` num raio esférico de **6.0 blocos** do portador (exclui o próprio portador)
- **Dano**: **12.0** (float) via `target.hurt(DamageSource.mob(entity), 12.0f)` (bytecode 184–195)
- **Knockback**: vetor do portador para o alvo, normalizado, força **0.8**, elevação **0.5** (bytecode 200–235)
- **Busca de alvos**: `level.getEntitiesOfClass(LivingEntity.class, AABB(px-6, py-6, pz-6, px+6, py+6, pz+6))` (bytecode 138–168)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.EXPLOSION` na posição do portador (bytecode 240–268)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Raio de busca (AABB) | 6.0 blocos | `ldc 6.0` (offsets 145, 154, 160, 169) |
| Dano base | 12.0 | `ldc 12.0f` (offset 188) |
| Força do knockback | 0.8 | `ldc 0.8f` (offset 206) |
| Elevação vertical do knockback | 0.5 | `ldc 0.5f` (offset 219) |
| Cooldown | 100 ticks | `bipush 100` (offset 119) |
| Partícula | `ParticleTypes.EXPLOSION` | `getstatic #27` (offset 246) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Guard.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 12.0f)`
- **Consumidor de knockback**: `LivingEntity.knockback(0.8, dx, dz)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Guard.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 82–270 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — conferido em `scratch/cat-analyses/gauntlet-of-guard.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar dano/knockback radial de 6 blocos ao soltar uso do Gauntlet of Guard, ou tag NBT `Cooldown=100`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — método `releaseUsing` (linhas 82–270 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-guard.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.