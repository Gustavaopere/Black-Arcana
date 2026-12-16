# Tidal Claws — Grappling Hook

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `19/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:tidal_claws`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Tidal_Claws`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão *use* após carga (qualquer duração)
- **Animação de uso**: `UseAnim.BLOCK` (herdada)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 155–156)
- **Cooldown pós-ativação**: **60 ticks** (3 segundos) aplicado ao stack via tag NBT `Cooldown` (bytecode 163–179)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 155)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Tidal Claws (parâmetro `stack`)

## 4. Efeitos
### 4.1 Disparo de projétil *GrapplingHook*
- **Entidade projetil**: `ModEntities.GRAPPLING_HOOK.get()` (offset `#25`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 182–184)
- **Velocidade**: vetor olhar normalizado × **2.0** + movimento do portador (bytecode 194–225)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 228)
- **Spawn**: `level.addFreshEntity(projectile)` (bytecode 231)

### 4.2 Partículas cliente
- **Partícula**: `ParticleTypes.SPLASH` na posição do portador (bytecode 236–260)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 60 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 60 ticks | `bipush 60` (offset 169) |
| Velocidade do projétil | 2.0 × vetor olhar | `ldc 2.0f` (offset 200) |
| Entidade do projétil | `ModEntities.GRAPPLING_HOOK` | `getstatic #25` (offset 189) |
| Partícula | `ParticleTypes.SPLASH` | `getstatic #27` (offset 242) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Tidal_Claws.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → `GrapplingHookEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 60)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Tidal_Claws.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 135–265 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Tidal_Claws` — conferido em `scratch/cat-analyses/tidal-claws.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de `GrapplingHookEntity` com owner = portador, velocidade 2.0, ou tag NBT `Cooldown=60`. O comportamento de puxar o jogador é lógica da entidade projetil. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Tidal_Claws` — método `releaseUsing` (linhas 135–265 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/tidal-claws.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.