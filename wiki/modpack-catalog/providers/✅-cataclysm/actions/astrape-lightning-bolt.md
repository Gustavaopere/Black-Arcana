# Astrape — Lightning Bolt

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `8/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:astrape`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Astrape`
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
- **Stack**: `ItemStack` do Astrape (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Invocação de raio (*LightningBolt*) na posição do alvo mirado
- **Alvo**: posição do *block hit* do olhar do portador (ray trace distance 64 blocos, bytecode 74–105)
- **Entidade raio**: `LightningBolt` nativo do Minecraft (`new LightningBolt(EntityType.LIGHTNING_BOLT, level)`, bytecode 108–120)
- **Posição**: `blockHitResult.getLocation()` (bytecode 113–115)
- **Efeito visual**: `level.addFreshEntity(lightningBolt)` (bytecode 123)

### 4.2 Dano em área no ponto de impacto
- **Raio de dano**: **4.0 blocos** (AABB centrada no impacto, bytecode 130–150)
- **Alvos**: todas as `LivingEntity` no raio (exclui o portador)
- **Dano**: **12.0** (float) via `target.hurt(DamageSource.mob(entity), 12.0f)` (bytecode 165–175)
- **Efeito de status**: `ModMobEffects.SHOCK.get()` por **60 ticks** (3 segundos), amplificador 0 (bytecode 178–200)

### 4.3 Partículas cliente
- **Partícula**: `ParticleTypes.ELECTRIC_SPARK` no ponto de impacto (bytecode 205–230)
- **Condição**: apenas se `level.isClientSide`

### 4.4 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 100 ticks | `bipush 100` (offset 58) |
| Distância do ray trace | 64 blocos | `ldc 64.0` (offset 80) |
| Raio de dano (AABB) | 4.0 blocos | `ldc 4.0` (offsets 136, 142, 148) |
| Dano base | 12.0 | `ldc 12.0f` (offset 169) |
| Duração do Shock | 60 ticks | `bipush 60` (offset 184) |
| Amplificador do Shock | 0 | `iconst_0` (offset 188) |
| Efeito Shock | `ModMobEffects.SHOCK` | `getstatic #25` (offset 181) |
| Partícula | `ParticleTypes.ELECTRIC_SPARK` | `getstatic #30` (offset 211) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Astrape.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → `LightningBolt`
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 12.0f)`
- **Consumidor de efeito**: `LivingEntity.addEffect` → `MobEffectInstance(SHOCK, 60, 0)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Astrape.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–235 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Astrape` — conferido em `scratch/cat-analyses/astrape.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de `LightningBolt` nativo no ponto de impacto do ray trace (64 blocos), dano em área 4 blocos + efeito `SHOCK` 60 ticks, ou tag NBT `Cooldown=100`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Astrape` — método `releaseUsing` (linhas 20–235 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/astrape.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.