# Gauntlet of Maelstrom — Maelstrom Charge

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `4/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_maelstrom`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `use` (botão direito) → carrega (`onUseTick` periódico) → `releaseUsing` dispara efeito final
- **Animação de uso**: `UseAnim.BOW` (offset `#19`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#25`, bytecode 17–18)
- **Carga completa**: `getUseDuration(stack) - remainingUseTicks <= 20` (bytecode 105–110) — requer ~71980 ticks de carga
- **Execução do efeito**: apenas no servidor (`level.isClientSide == false`, bytecode 113–114)

## 3. Condições
- **Lado**: servidor apenas para efeito principal (`level.isClientSide` verificado no bytecode offset 113); partículas de carga apenas cliente
- **Entidade viva**: `Player` portador do item
- **Stack**: `ItemStack` do Gauntlet of Maelstrom
- **Carga mínima**: 20 ticks restantes ou menos (carga quase completa)
- **Cooldown**: aplicado no `releaseUsing` via `ItemCooldowns.addCooldown(this, 100)` — 100 ticks (5 segundos)

## 4. Efeitos
### 4.1 Invocação de *Maelstrom* (entidade de projeto/área)
- **Tipo de entidade**: `ModEntityTypes.MAELSTROM.get()` (offset `#31`, `DeferredHolder.get()`)
- **Posição**: `player.position()` + look vector * 2.0 (bytecode 135–155)
- **Owner**: `maelstrom.setOwner(player)` (bytecode 165)
- **Direção**: herdada do look vector do jogador no momento do release
- **Partículas de carga (cliente)**: durante `onUseTick`, `ParticleTypes.CLOUD` na posição do jogador (bytecode 190–220), apenas se `level.isClientSide`

### 4.2 Cooldown pós-uso
- **Cooldown**: 100 ticks (5 segundos) via `player.getCooldowns().addCooldown(this, 100)` (bytecode 175–180)

### 4.3 Propriedades de combate
- **`canDisableShield`**: retorna `true` (bytecode 240–241)
- **`isEnchantable`**: retorna `true` (bytecode 252–253)
- **`getEnchantmentValue`**: retorna `16` (bytecode 264–265)
- **`canAttackBlock`**: retorna `true` apenas se jogador **não** for criativo (bytecode 274–281)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset 25) |
| Limiar de carga completa | 20 ticks restantes | `ldc 20` (offset 105) |
| Offset de spawn (frente) | 2.0 blocos | `ldc 2.0d` (offset 145) |
| Cooldown | 100 ticks (5s) | `ldc 100` (offset 175) |
| Partícula de carga | `ParticleTypes.CLOUD` | `getstatic #43` (offset 196) |
| Enchantability | 16 | `bipush 16` (offset 264) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Maelstrom.releaseUsing` (`public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Validador de carga**: `getUseDuration - remainingUseTicks <= 20`
- **Consumidor de entidade**: `Level.addFreshEntity` (entidade `MAELSTROM`)
- **Gerenciador de cooldown**: `ItemCooldowns.addCooldown`
- **Produtor de partículas (carga)**: `Level.addParticle` (lado cliente, `CLOUD`)
- **Configuração externa**: nenhuma

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Maelstrom.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–285 (métodos `<init>`, `getUseAnimation`, `getUseDuration`, `use`, `onUseTick`, `releaseUsing`, `canDisableShield`, `isEnchantable`, `getEnchantmentValue`, `canAttackBlock`, `appendHoverText`)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom` — conferido em `scratch/cat-analyses/gauntlet-of-maelstrom-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica nesta ativação.
- **Entidade invocada**: `MAELSTROM` (tipo customizado do mod) — comportamento pós-spawn não coberto por esta ficha (boundary de integração).
- **Integração futura**: se um sistema de perks quiser reagir ao "Maelstrom Charge", deve observar `EntityJoinLevelEvent` para `MAELSTROM` com owner sendo o jogador, ou o cooldown de 100 ticks no item. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Maelstrom` — métodos `releaseUsing`, `onUseTick`, `use`, `getUseAnimation`, `getUseDuration` (linhas 0–285 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-maelstrom-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.