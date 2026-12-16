# Soul Render — Render Rush

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `14/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:soul_render`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Soul_Render`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga completa (não agachado)
- **Animação de uso**: `UseAnim.SPEAR` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 34–35) E `!entity.isShiftKeyDown()` (bytecode 41–42)
- **Cooldown pós-ativação**: **100 ticks** (5 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 52–68)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 34)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Soul Render (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Dash teleport do portador através de entidades
- **Alvo**: primeira `LivingEntity` hostil no ray trace (distância 20 blocos, bytecode 74–120)
- **Se alvo encontrado**: teleporta para posição atrás do alvo (`target.position().add(lookVec.scale(-2.0))`, bytecode 123–145)
- **Se nenhum alvo**: dash simples 12 blocos na direção do olhar (bytecode 148–170)
- **Queda**: `entity.fallDistance = 0.0f` (bytecode 173)

### 4.2 Dano no alvo teleportado (se houver)
- **Dano**: **16.0** (float) via `target.hurt(DamageSource.mob(entity), 16.0f)` (bytecode 178–188)
- **Efeito**: `ModMobEffects.SOUL_REND.get()` por **100 ticks** (5 segundos), amplificador 0 (bytecode 191–213)

### 4.3 Partículas de alma
- **Partícula**: `ParticleTypes.SOUL` na origem e destino (bytecode 218–260)
- **Condição**: apenas se `level.isClientSide`

### 4.4 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 100 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 100 ticks | `bipush 100` (offset 58) |
| Distância do ray trace | 20 blocos | `ldc 20.0` (offset 80) |
| Offset atrás do alvo | 2.0 blocos | `ldc 2.0f` (offset 129) |
| Distância do dash (fallback) | 12.0 blocos | `ldc 12.0f` (offset 154) |
| Dano no alvo | 16.0 | `ldc 16.0f` (offset 182) |
| Duração do Soul Rend | 100 ticks | `bipush 100` (offset 197) |
| Amplificador do Soul Rend | 0 | `iconst_0` (offset 201) |
| Efeito Soul Rend | `ModMobEffects.SOUL_REND` | `getstatic #25` (offset 194) |
| Partícula | `ParticleTypes.SOUL` | `getstatic #30` (offset 224) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Soul_Render.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de teleporte**: `LivingEntity.teleportTo(x, y, z)`
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 16.0f)`
- **Consumidor de efeito**: `LivingEntity.addEffect` → `MobEffectInstance(SOUL_REND, 100, 0)`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 100)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Soul_Render.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–265 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Soul_Render` — conferido em `scratch/cat-analyses/soul-render.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar teleport para trás de alvo hostil (ray trace 20 blocos) + dano 16.0 + efeito `SOUL_REND` 100 ticks, ou dash fallback 12 blocos, ou tag NBT `Cooldown=100`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Soul_Render` — método `releaseUsing` (linhas 20–265 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/soul-render.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.