# The Annihilator — Dual Wield Burst

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `15/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:the_annihilator`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.The_Annihilator`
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
- **Stack**: `ItemStack` do The Annihilator (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)
- **Requer offhand vazio ou compatível**: verifica `entity.getOffhandItem().isEmpty()` (bytecode 48–55)

## 4. Efeitos
### 4.1 Disparo de 2 projéteis *AnnihilatorBolt* (dual wield)
- **Entidade projetil**: `ModEntities.ANNIHILATOR_BOLT.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 74–76)
- **Padrão**: 2 projéteis com spread horizontal ±5° (loop `i=0..1`, bytecode 88–200)
- **Rotação**: `yaw` do portador ± `5°` (bytecode 105–130)
- **Pitch**: `entity.getXRot()` (bytecode 135)
- **Velocidade**: vetor direção × **3.5** (bytecode 145–170)
- **Dano base**: **10.0** (float, bytecode 177)
- **Knockback**: **2** (inteiro, bytecode 181)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 184)
- **Spawn**: `level.addFreshEntity(projectile)` cada iteração (bytecode 187)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.SOUL_FIRE_FLAME` na posição do portador (bytecode 205–230)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 60 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 60 ticks | `bipush 60` (offset 58) |
| Número de projéteis | 2 | `iconst_2` / loop condition (offsets 88, 200) |
| Spread angular | ±5° (±0.087 rad) | `ldc 0.0872665f` (offset 111) |
| Velocidade do projétil | 3.5 × vetor direção | `ldc 3.5f` (offset 151) |
| Dano base do projétil | 10.0 | `ldc 10.0f` (offset 177) |
| Knockback do projétil | 2 | `iconst_2` (offset 181) |
| Partícula | `ParticleTypes.SOUL_FIRE_FLAME` | `getstatic #27` (offset 211) |
| Entidade do projétil | `ModEntities.ANNIHILATOR_BOLT` | `getstatic #22` (offset 95) |

## 6. Produtores / Consumidores
- **Produtor direto**: `The_Annihilator.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → 2× `AnnihilatorBoltEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 60)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `The_Annihilator.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–235 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.The_Annihilator` — conferido em `scratch/cat-analyses/the-annihilator.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de 2 `AnnihilatorBoltEntity` com spread ±5°, dano 10.0, velocidade 3.5, ou tag NBT `Cooldown=60`. Requer offhand vazio. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.The_Annihilator` — método `releaseUsing` (linhas 20–235 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/the-annihilator.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.