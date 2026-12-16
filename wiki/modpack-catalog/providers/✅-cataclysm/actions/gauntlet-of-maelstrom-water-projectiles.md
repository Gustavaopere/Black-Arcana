# Gauntlet of Maelstrom — Water Projectiles

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `6/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_maelstrom`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga (qualquer duração)
- **Animação de uso**: `UseAnim.BLOCK` (herdada)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 105–106)
- **Cooldown pós-ativação**: **100 ticks** (5 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 113–129)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 105)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Gauntlet of Maelstrom (parâmetro `stack`)

## 4. Efeitos
### 4.1 Disparo de 8 projéteis *WaterSlash* em espiral
- **Entidade projetil**: `ModEntities.WATER_SLASH.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 138–140)
- **Padrão**: 8 projéteis espaçados em 45° no plano horizontal (loop `i=0..7`, bytecode 152–278)
- **Rotação base**: `yaw` do portador + `i * 45°` (bytecode 168–195)
- **Pitch**: `entity.getXRot()` (bytecode 200–202)
- **Velocidade**: vetor direção × **2.0** (bytecode 220–245)
- **Dano base**: **8.0** (float, bytecode 252)
- **Knockback**: **2** (inteiro, bytecode 256)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 259)
- **Spawn**: `level.addFreshEntity(projectile)` (bytecode 262)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.SPLASH` na posição do portador (bytecode 273–298)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Número de projéteis | 8 | Loop `iconst_8` / `if_icmpge` (offsets 152, 278) |
| Espaçamento angular | 45° (π/4 rad) | `ldc 0.7853982f` (offset 180) ≈ π/4 |
| Velocidade do projétil | 2.0 × vetor direção | `ldc 2.0f` (offset 226) |
| Dano base do projétil | 8.0 | `ldc 8.0f` (offset 252) |
| Knockback do projétil | 2 | `iconst_2` (offset 256) |
| Cooldown | 100 ticks | `bipush 100` (offset 119) |
| Partícula | `ParticleTypes.SPLASH` | `getstatic #27` (offset 279) |
| Entidade do projétil | `ModEntities.WATER_SLASH` | `getstatic #22` (offset 143) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Maelstrom.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → 8× `WaterSlashEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Maelstrom.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 82–300 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom` — conferido em `scratch/cat-analyses/gauntlet-of-maelstrom.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de 8 `WaterSlashEntity` em espiral 45° ao soltar uso do Gauntlet of Maelstrom, ou tag NBT `Cooldown=100`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom` — método `releaseUsing` (linhas 82–300 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-maelstrom.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.