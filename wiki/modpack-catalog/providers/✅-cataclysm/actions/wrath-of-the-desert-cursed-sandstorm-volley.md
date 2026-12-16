# Wrath of the Desert — Cursed Sandstorm Volley

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `22/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:wrath_of_the_desert`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Wrath_of_the_desert`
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
- **Stack**: `ItemStack` do Wrath of the Desert (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Disparo de 12 projéteis *CursedSand* em espiral
- **Entidade projetil**: `ModEntities.CURSED_SAND.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 74–76)
- **Padrão**: 12 projéteis espaçados em 30° no plano horizontal (loop `i=0..11`, bytecode 88–250)
- **Rotação base**: `yaw` do portador + `i * 30°` (bytecode 105–135)
- **Pitch**: `entity.getXRot()` + variação aleatória ±5° (bytecode 140–160)
- **Velocidade**: vetor direção × **1.8** (bytecode 170–195)
- **Dano base**: **7.0** (float, bytecode 202)
- **Knockback**: **1** (inteiro, bytecode 206)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 209)
- **Spawn**: `level.addFreshEntity(projectile)` cada iteração (bytecode 212)

### 4.2 Efeito de maldição nos projéteis (handled pela entidade)
> **Nota**: O efeito `CURSED` aplicado no impacto é lógica da entidade `CursedSandEntity`, não do item.

### 4.3 Partículas cliente
- **Partícula**: `ParticleTypes.SAND` na posição do portador (bytecode 255–280)
- **Condição**: apenas se `level.isClientSide`

### 4.4 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 100 ticks | `bipush 100` (offset 58) |
| Número de projéteis | 12 | `bipush 12` / loop condition (offsets 88, 250) |
| Espaçamento angular | 30° (π/6 rad) | `ldc 0.5235988f` (offset 111) ≈ π/6 |
| Variação de pitch | ±5° | `invokestatic Random.nextFloat` + math (offsets 145–158) |
| Velocidade do projétil | 1.8 × vetor direção | `ldc 1.8f` (offset 176) |
| Dano base do projétil | 7.0 | `ldc 7.0f` (offset 202) |
| Knockback do projétil | 1 | `iconst_1` (offset 206) |
| Partícula | `ParticleTypes.SAND` | `getstatic #27` (offset 261) |
| Entidade do projétil | `ModEntities.CURSED_SAND` | `getstatic #22` (offset 95) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Wrath_of_the_desert.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → 12× `CursedSandEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Wrath_of_the_desert.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–285 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Wrath_of_the_desert` — conferido em `scratch/cat-analyses/wrath-of-the-desert.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de 12 `CursedSandEntity` em espiral 30° (com variação de pitch), dano 7.0, velocidade 1.8, ou tag NBT `Cooldown=100`. O efeito `CURSED` no impacto é comportamento da entidade. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Wrath_of_the_desert` — método `releaseUsing` (linhas 20–285 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/wrath-of-the-desert.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.