# Sandstorm in a Bottle

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `5/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:sandstorm_in_a_bottle`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `use` — clique direito (botão de uso) com o item na mão principal
- **Animação de uso**: padrão de `Item` (`UseAnim.NONE` — não sobrescreve `getUseAnimation`)
- **Duração máxima de uso**: padrão de `Item` (não sobrescreve `getUseDuration`)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 7–10)
- **Requisito de carga**: nenhuma — executa imediatamente ao ativar `use`

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no início do método `use`, bytecode 7–10)
- **Item**: `Sandstorm_In_A_Bottle` (extends `net.minecraft.world.item.Item`, não é armor, não encantável)
- **Mão**: mão principal (`InteractionHand.MAIN_HAND` via `getItemInHand`)
- **Entidade**: `Player` (qualquer jogador)
- **Cooldown**: configurado via `CMCommonConfig$SandstormInABottle.cooldown` (int, em ticks)

## 4. Efeitos
### 4.1 Efeito principal — Invocação dupla de tempestades de areia
- **Ação**: Spawna **2** entidades `Sandstorm_Entity` em posições opostas ao redor do jogador (raio 6 blocos)
- **Bytecode**: loop `i=0,1` (offsets 17–118):
  - `angle = i * π` (offsets 23–28)
  - `sx = player.getX() + cos(angle) * 6.0` (offsets 31–44)
  - `sy = player.getY()` (offsets 47–50)
  - `sz = player.getZ() + sin(angle) * 6.0` (offsets 53–66)
  - `new Sandstorm_Entity(level, sx, sy, sz, 200, angle, player)` (offsets 69–88)
  - `level.addFreshEntity(entity)` (offsets 91–96)
- **Entidade**: `Sandstorm_Entity` (classe `com.github.L_Ender.cataclysm.entity.effect.Sandstorm_Entity`, construtor `(Level, double, double, double, int, float, LivingEntity)`)
- **Parâmetros da entidade**: lifetime=200 ticks, ângulo=0 ou π, owner=player

### 4.2 Cooldown do item
- **Ação**: `player.getCooldowns().addCooldown(this, configCooldown)` — aplica cooldown global ao item
- **Bytecode**: offsets 104–112 (apenas se `addFreshEntity` retornar true)
- **Configuração**: `CMCommonConfig$SandstormInABottle.cooldown` (static int field, offset `#53`)
- **Momento**: após spawn bem-sucedido de cada entidade (dentro do loop, mas cooldown aplicado uma vez por uso bem-sucedido)

### 4.3 Retorno
- **Sucesso**: `InteractionResultHolder.success(stack)` (offsets 121–125)
- **Cliente**: retorna success sem efeitos (branch `ifne 121` no bytecode 10)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Número de tempestades | 2 (fixo) | loop `iconst_0` a `iconst_2` (offsets 14–20) |
| Raio de spawn | 6.0 blocos | `ldc #30` = `6.0f` (offsets 41, 63) |
| Ângulos | 0, π radianos | `i2f` * `PI` (3.1415927f, offset `#21`) (offsets 23–28) |
| Lifetime da entidade | 200 ticks | `sipush 200` (offset 80) |
| Cooldown (config) | `CMCommonConfig$SandstormInABottle.cooldown` (int, ticks) | `getstatic #53` (offset 109) |
| Encantável | `false` | `isEnchantable` retorna `iconst_0` (offset 289) |
| Encantável em livro | `false` | `isBookEnchantable` retorna `iconst_0` (offset 303) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Sandstorm_In_A_Bottle.use` (método público, bytecode offsets 0–126)
- **Consumidor de entidade**: `ServerLevel.addFreshEntity(Sandstorm_Entity)` ×2 (bytecode 91–96)
- **Consumidor de cooldown**: `ItemCooldowns.addCooldown(this, configCooldown)` (bytecode 104–112)
- **Configuração consumida**: `CMCommonConfig$SandstormInABottle.cooldown` (static field read, offset 109)
- **Classe de entidade spawnada**: `Sandstorm_Entity` (offset `#40`, construtor `(Level, double, double, double, int, float, LivingEntity)`)

## 7. Autoria / Estado
- **Código-fonte**: `Sandstorm_In_A_Bottle.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **SHA-256 da classe**: `b4f8ce5ccc0c0b5876477db93dc96a1a1986d2a87d53f80739d99447c99517e4`
- **Offsets de bytecode relevantes**: 0–126 (método `use` completo, linhas 167–236 do arquivo de análise)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle` — conferido em `scratch/cat-analyses/sandstorm-bottle-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste item.
- **Integração futura**: se um sistema de perks quiser reagir ao uso do Sandstorm in a Bottle, deve observar `PlayerInteractEvent.RightClickItem` com `Sandstorm_In_A_Bottle` ou o spawn de `Sandstorm_Entity` via `EntityJoinLevelEvent` (2 entidades simultâneas em posições opostas, raio 6 blocos). O cooldown é gerenciado nativamente via `ItemCooldowns`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Sandstorm_In_A_Bottle` — método `use` (linhas 167–236 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/sandstorm-bottle-full.txt` (SHA-1 do JAR conferido, SHA-256 da classe `b4f8ce5ccc0c0b5876477db93dc96a1a1986d2a87d53f80739d99447c99517e4`).
**Data da certificação**: 2026-12-15.