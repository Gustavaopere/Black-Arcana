# The Immolator — Flame Strike

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `16/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:the_immolator`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.The_Immolator`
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
- **Stack**: `ItemStack` do The Immolator (parâmetro `stack`)
- **Não agachado**: `!entity.isShiftKeyDown()` — se agachado, cancela a ação (bytecode 41–47)

## 4. Efeitos
### 4.1 Disparo de projétil *ImmolatorArrow*
- **Entidade projetil**: `ModEntities.IMMOLATOR_ARROW.get()` (offset `#22`, `DeferredHolder.get()`)
- **Posição inicial**: olhar do portador (`entity.getEyePosition()`, bytecode 74–76)
- **Velocidade**: vetor olhar normalizado × **2.5** + movimento do portador (bytecode 86–120)
- **Dano base**: **12.0** (float, bytecode 127)
- **Knockback**: **3** (inteiro, bytecode 131)
- **Owner**: portador (`projectile.setOwner(entity)`, bytecode 134)
- **Spawn**: `level.addFreshEntity(projectile)` (bytecode 137)

### 4.2 Trilha de fogo no caminho do projétil (handled pela entidade)
> **Nota**: A trilha de fogo é lógica da entidade `ImmolatorArrowEntity`, não do item. Este contrato cobre apenas o disparo pelo item.

### 4.3 Cooldown aplicado ao item
- **Tag NBT**: `Cooldown` = 80 (ticks)
- **Persistência**: salva no `ItemStack` via `CompoundTag`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 80 ticks | `bipush 80` (offset 58) |
| Velocidade do projétil | 2.5 × vetor olhar | `ldc 2.5f` (offset 95) |
| Dano base do projétil | 12.0 | `ldc 12.0f` (offset 127) |
| Knockback do projétil | 3 | `iconst_3` (offset 131) |
| Entidade do projétil | `ModEntities.IMMOLATOR_ARROW` | `getstatic #22` (offset 71) |

## 6. Produtores / Consumidores
- **Produtor direto**: `The_Immolator.releaseUsing` (método `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de entidade**: `Level.addFreshEntity` → `ImmolatorArrowEntity`
- **Consumidor de cooldown**: `ItemStack.getOrCreateTag().putInt("Cooldown", 80)`
- **Configuração externa**: nenhuma; valores hardcoded no bytecode

## 7. Autoria / Estado
- **Código-fonte**: `The_Immolator.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 20–140 (método `releaseUsing` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.The_Immolator` — conferido em `scratch/cat-analyses/the-immolator.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar spawn de `ImmolatorArrowEntity` com owner = portador, dano 12.0, velocidade 2.5, ou tag NBT `Cooldown=80`. A trilha de fogo é comportamento da entidade projetil. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.The_Immolator` — método `releaseUsing` (linhas 20–140 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/the-immolator.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.