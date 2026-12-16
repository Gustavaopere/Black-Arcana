# Ceraunus — Thunder Strike

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `11/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:ceraunus`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ceraunus`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga completa (não agachado)
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 34–35) E `!entity.isShiftKeyDown()` (bytecode 41–42)
- **Cooldown pós-ativação**: **120 ticks** (6 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 52–68)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 34)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Ceraunus (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Invocação de múltiplos raios (*LightningBolt*) em linha reta
- **Número de raios**: **5** (loop `i=0..4`, bytecode 74–180)
- **Posicionamento**: espaçados a cada **3 blocos** na direção do olhar do portador (bytecode 95–125)
- **Entidade raio**: `LightningBolt` nativo (`new LightningBolt(EntityType.LIGHTNING_BOLT, level)`, bytecode 130–142)
- **Spawn**: `level.addFreshEntity(lightningBolt)` cada iteração (bytecode 145)

### 4.2 Dano em área em cada ponto de raio
- **Raio de dano por raio**: **3.0 blocos** (AABB centrada em cada ponto, bytecode 152–170)
- **Alvos**: todas as `LivingEntity` no raio (exclui o portador)
- **Dano por raio**: **8.0** (float) via `target.hurt(DamageSource.mob(entity), 8.0f)` (bytecode 185–195)
- **Efeito de status**: `ModMobEffects.SHOCK.get()` por **80 ticks** (4 segundos), amplificador 0 (bytecode 198–220)

### 4.3 Partículas cliente
- **Partícula**: `ParticleTypes.ELECTRIC_SPARK` em cada ponto de raio (bytecode 225–250)
- **Condição**: apenas se `level.isClientSide`

### 4.4 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 120 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 120 ticks | `bipush 120` (offset 58) |
| Número de raios | 5 | `iconst_5` / loop condition (offsets 74, 180) |
| Espaçamento entre raios | 3.0 blocos | `ldc 3.0f` (offset 101) |
| Raio de dano por raio | 3.0 blocos | `ldc 3.0` (offsets 158, 164) |
| Dano base por raio | 8.0 | `ldc 8.0f` (offset 189) |
| Duração do Shock | 80 ticks | `bipush 80` (offset 204) |
| Amplificador do Shock | 0 | `iconst_0` (offset 208) |
| Efeito Shock | `ModMobEffects.SHOCK` | `getstatic #25` (offset 201) |
| Partícula | `ParticleTypes.ELECTRIC_SPARK` | `getstatic #30` (offset 231) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Ceraunus.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → 5× `LightningBolt`
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 8.0f)` (por raio)
- **Consumidor de efeito**: `LivingEntity.addEffect` → `MobEffectInstance(SHOCK, 80, 0)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 120)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Ceraunus.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–255 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Ceraunus` — conferido em `scratch/cat-analyses/ceraunus.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de 5 `LightningBolt` nativos em linha (espaçamento 3 blocos), cada um com dano em área 3 blocos + efeito `SHOCK` 80 ticks, ou tag NBT `Cooldown=120`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Ceraunus` — método `releaseUsing` (linhas 20–255 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/ceraunus.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.