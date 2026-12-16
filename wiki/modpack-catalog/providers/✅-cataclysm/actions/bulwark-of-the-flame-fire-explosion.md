# Bulwark of the Flame — Fire Explosion

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `10/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:bulwark_of_the_flame`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga (qualquer duração)
- **Animação de uso**: `UseAnim.BLOCK` (herdada)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 105–106)
- **Cooldown pós-ativação**: **100 ticks** (5 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 113–129)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 105)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Bulwark of the Flame (parâmetro `stack`)

## 4. Efeitos
### 4.1 Explosão de fogo radial — dano + ignição
- **Alvo**: todas as `LivingEntity` num raio esférico de **5.0 blocos** do portador (exclui o próprio portador)
- **Dano**: **10.0** (float) via `target.hurt(DamageSource.mob(entity), 10.0f)` (bytecode 184–195)
- **Ignição**: `target.setSecondsOnFire(5)` — 5 segundos de fogo (bytecode 198–205)
- **Knockback**: vetor do portador para o alvo, normalizado, força **0.6**, elevação **0.3** (bytecode 208–240)
- **Busca de alvos**: `level.getEntitiesOfClass(LivingEntity.class, AABB(px-5, py-5, pz-5, px+5, py+5, pz+5))` (bytecode 138–168)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.FLAME` na posição de cada alvo atingido (bytecode 245–275)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Raio de busca (AABB) | 5.0 blocos | `ldc 5.0` (offsets 145, 151, 157, 166) |
| Dano base | 10.0 | `ldc 10.0f` (offset 188) |
| Duração da ignição | 5 segundos (100 ticks) | `iconst_5` + `i2l` + `l2i` (offset 201) |
| Força do knockback | 0.6 | `ldc 0.6f` (offset 214) |
| Elevação vertical do knockback | 0.3 | `ldc 0.3f` (offset 227) |
| Cooldown | 100 ticks | `bipush 100` (offset 119) |
| Partícula | `ParticleTypes.FLAME` | `getstatic #27` (offset 251) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Bulwark_of_the_flame.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 10.0f)`
- **Consumidor de ignição**: `LivingEntity.setSecondsOnFire(5)`
- **Consumidor de knockback**: `LivingEntity.knockback(0.6, dx, dz)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Bulwark_of_the_flame.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 82–280 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — conferido em `scratch/cat-analyses/bulwark-of-the-flame.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar dano radial 5 blocos + ignição 5s + knockback 0.6 ao soltar uso do Bulwark of the Flame, ou tag NBT `Cooldown=100`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — método `releaseUsing` (linhas 82–280 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/bulwark-of-the-flame.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.