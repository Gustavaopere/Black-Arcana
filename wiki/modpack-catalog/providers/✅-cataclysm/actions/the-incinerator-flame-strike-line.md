# The Incinerator — Flame Strike Line

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `17/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:the_incinerator`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.The_Incinerator`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onUseTick` — tick periódico enquanto o jogador segura *use* (botão direito) com o item na mão principal
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)
- **Frequência**: a cada **20 ticks** (1 segundo) — verifica `useDuration % 20 == 0` (bytecode 37–44)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 26)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do The Incinerator (parâmetro `stack`)
- **Timer interno**: executa apenas quando `stack.getOrCreateTag().getInt("UseDuration") % 20 == 0`

## 4. Efeitos
### 4.1 Linha de fogo (flame strike) na direção do olhar
- **Comprimento**: **16 blocos** (loop `i=1..16`, bytecode 53–180)
- **Largura**: **1.5 blocos** (AABB centrada em cada ponto, bytecode 70–90)
- **Posição base**: olhar do portador (`entity.getEyePosition()`, bytecode 47–50)
- **Direção**: vetor olhar normalizado (`entity.getLookAngle()`, bytecode 50–53)
- **Dano por ponto**: **6.0** (float) via `target.hurt(DamageSource.mob(entity), 6.0f)` (bytecode 115–125)
- **Ignição**: `target.setSecondsOnFire(3)` — 3 segundos de fogo (bytecode 128–135)
- **Alvos**: todas as `LivingEntity` em cada ponto da linha (exclui o portador)

### 4.2 Partículas de fogo ao longo da linha
- **Partícula**: `ParticleTypes.FLAME` em cada ponto (bytecode 138–165)
- **Condição**: apenas se `level.isClientSide`

### 4.3 Incremento do timer de uso
- **Tag NBT**: `UseDuration` incrementado a cada tick (bytecode 30–36)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Intervalo de execução | 20 ticks | `bipush 20` (offset 37) + `irem` (offset 41) |
| Comprimento da linha | 16 blocos | `bipush 16` (offset 53) / loop condition |
| Largura da busca (AABB) | 1.5 blocos | `ldc 1.5` (offsets 76, 82) |
| Dano por ponto | 6.0 | `ldc 6.0f` (offset 119) |
| Duração da ignição | 3 segundos (60 ticks) | `iconst_3` (offset 131) |
| Partícula | `ParticleTypes.FLAME` | `getstatic #27` (offset 144) |
| Tag NBT do timer | `UseDuration` | `ldc "UseDuration"` (offset 30) |

## 6. Produtores / Consumidores
- **Produtor direto**: `The_Incinerator.onUseTick` (método `public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Consumidor de dano**: `LivingEntity.hurt(DamageSource.mob(entity), 6.0f)` (por ponto da linha)
- **Consumidor de ignição**: `LivingEntity.setSecondsOnFire(3)`
- **Consumidor de timer**: `ItemStack.getOrCreateTag().putInt("UseDuration", newValue)`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `The_Incinerator.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–185 (método `onUseTick` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.The_Incinerator` — conferido em `scratch/cat-analyses/the-incinerator.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar linha de 16 pontos com dano 6.0 + ignição 3s a cada 20 ticks durante uso contínuo, ou tag NBT `UseDuration` incrementando. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.The_Incinerator` — método `onUseTick` (linhas 48–185 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/the-incinerator.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.