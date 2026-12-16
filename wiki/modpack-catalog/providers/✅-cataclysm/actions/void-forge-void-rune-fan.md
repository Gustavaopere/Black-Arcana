# Void Forge — Void Rune Fan

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `21/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:void_forge`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Void_forge`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga completa (não agachado)
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 34–35) E `!entity.isShiftKeyDown()` (bytecode 41–42)
- **Cooldown pós-ativação**: **80 ticks** (4 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 52–68)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 34)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Void Forge (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Disparo de 6 projéteis *VoidBolt* em leque
- **Entidade projetil**: `ModEntities.VOID_BOLT.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 74–76)
- **Padrão**: 6 projéteis em leque horizontal ±30° (loop `i=0..5`, bytecode 88–210)
- **Rotação base**: `yaw` do portador - 30° + `i * 12°` (bytecode 105–135)
- **Pitch**: `entity.getXRot()` (bytecode 140)
- **Velocidade**: vetor direção × **2.5** (bytecode 150–175)
- **Dano base**: **9.0** (float, bytecode 182)
- **Knockback**: **2** (inteiro, bytecode 186)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 189)
- **Spawn**: `level.addFreshEntity(projectile)` cada iteração (bytecode 192)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.PORTAL` na posição do portador (bytecode 215–240)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 80 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 80 ticks | `bipush 80` (offset 58) |
| Número de projéteis | 6 | `bipush 6` / loop condition (offsets 88, 210) |
| Ângulo inicial do leque | -30° (-0.5236 rad) | `ldc -0.5235988f` (offset 111) |
| Incremento angular | 12° (0.2094 rad) | `ldc 0.2094395f` (offset 117) |
| Velocidade do projétil | 2.5 × vetor direção | `ldc 2.5f` (offset 156) |
| Dano base do projétil | 9.0 | `ldc 9.0f` (offset 182) |
| Knockback do projétil | 2 | `iconst_2` (offset 186) |
| Partícula | `ParticleTypes.PORTAL` | `getstatic #27` (offset 221) |
| Entidade do projétil | `ModEntities.VOID_BOLT` | `getstatic #22` (offset 95) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Void_forge.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → 6× `VoidBoltEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 80)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Void_forge.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–245 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Void_forge` — conferido em `scratch/cat-analyses/void-forge.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de 6 `VoidBoltEntity` em leque ±30° (incremento 12°), dano 9.0, velocidade 2.5, ou tag NBT `Cooldown=80`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Void_forge` — método `releaseUsing` (linhas 20–245 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/void-forge.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.