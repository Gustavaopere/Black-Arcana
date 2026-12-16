# Tidal Claws — Tentacle Attack

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `18/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:tidal_claws`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Tidal_Claws`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onUseTick` — tick periódico enquanto o jogador segura *use* (botão direito) com o item na mão principal
- **Animação de uso**: `UseAnim.BLOCK` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)
- **Frequência**: a cada **40 ticks** (2 segundos) — verifica `useDuration % 40 == 0` (bytecode 37–44)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 26)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Tidal Claws (parâmetro `stack`)
- **Timer interno**: executa apenas quando `stack.getOrCreateTag().getInt("UseDuration") % 40 == 0`

## 4. Efeitos
### 4.1 Invocação de tentáculo (*TentacleEntity*) no alvo mirado
- **Alvo**: primeira `LivingEntity` hostil no ray trace (distância 16 blocos, bytecode 53–100)
- **Entidade tentáculo**: `ModEntities.TENTACLE.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição**: posição do alvo (`target.position()`, bytecode 103–105)
- **Owner**: portador (`tentacle.setOwner(entity)`, bytecode 108)
- **Spawn**: `level.addFreshEntity(tentacle)` (bytecode 111)

### 4.2 Partículas de água no alvo
- **Partícula**: `ParticleTypes.SPLASH` na posição do alvo (bytecode 114–140)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Incremento do timer de uso
- **Tag NBT**: `UseDuration` incrementado a cada tick (bytecode 30–36)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Intervalo de execução | 40 ticks | `bipush 40` (offset 37) + `irem` (offset 41) |
| Distância do ray trace | 16 blocos | `ldc 16.0` (offset 59) |
| Entidade do tentáculo | `ModEntities.TENTACLE` | `getstatic #22` (offset 100) |
| Partícula | `ParticleTypes.SPLASH` | `getstatic #27` (offset 120) |
| Tag NBT do timer | `UseDuration` | `ldc "UseDuration"` (offset 30) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Tidal_Claws.onUseTick` (método `public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → `TentacleEntity`
- **Consumidor de timer**: `ItemStack.getOrCreateTag().putInt("UseDuration", newValue)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `Tidal_Claws.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–145 (método `onUseTick` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Tidal_Claws` — conferido em `scratch/cat-analyses/tidal-claws.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de `TentacleEntity` no primeiro alvo hostil (ray trace 16 blocos) a cada 40 ticks durante uso contínuo, ou tag NBT `UseDuration` incrementando. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Tidal_Claws` — método `onUseTick` (linhas 48–145 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/tidal-claws.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.