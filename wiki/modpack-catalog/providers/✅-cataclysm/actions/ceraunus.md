# Ceraunus — Wave Strike & Anchor Throw

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `5/27` — ação de equipamento (arma tipo tridente/lança) supervisionada pelo provider
- **Owner canônico**: `cataclysm:ceraunus`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ceraunus`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho principal**: `releaseUsing` — liberação do botão de uso (botão direito) após carregamento
- **Animação de uso**: `UseAnim.SPEAR` (bytecode offset `#39`)
- **Duração máxima de uso**: `72000` ticks (bytecode offset `#45`, valor `72000`)
- **Modo duplo** (bytecode 136–140 vs 315–410):
  - **Shift pressionado** (`isShiftKeyDown() == true`): **Wave Strike** — dispara 4 `Wave_Entity` em leque
  - **Shift não pressionado**: **Anchor Throw** — lança `Player_Ceraunus_Entity` ancorado ao item

- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 44–45)
- **Requisito de carga mínima**: `getPowerForTime(charge) >= 0.5` (bytecode 37–38, threshold `0.5d`)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 44)
- **Entidade viva**: `Player` portador do item (cast verificado no bytecode 25–28)
- **Stack**: `ItemStack` do Ceraunus (parâmetro `stack`)
- **Cooldown (Wave Strike)**: `CMCommonConfig$Ceraunus.cooldown` aplicado via `Player.getCooldowns().addCooldown` (bytecode 143–153)
- **Cooldown (Anchor Throw)**: mesmo cooldown config (bytecode 397–406)
- **Âncora existente**: Anchor Throw só executa se `THROWN_ANCHOR` data component **não** estiver presente no stack (bytecode 315–322)
- **World border**: Anchor Throw só executa se `player.blockPosition()` dentro dos limites do world border (bytecode 325–337)

## 4. Efeitos
### 4.1 Modo Wave Strike (Shift + releaseUsing)
- **Entidades spawnadas**: 4× `Wave_Entity` (`com.github.L_Ender.cataclysm.entity.effect.Wave_Entity`, bytecode `new #136` offset 244)
- **Posição de spawn**: calculada a partir do jogador + offset horizontal de 2.0 blocos na direção do olhar
  - `spawnX = player.getX() + 2.0 * cos(yawRad)` (bytecode 84–94)
  - `spawnY = player.getY()` (bytecode 96–102)
  - `spawnZ = player.getZ() + 2.0 * sin(yawRad)` (bytecode 102–112)
- **Direção**: leque de 4 ondas (ângulo base = `yaw + 90°`, step = 25°)
  - `angleStep = 25.0f` (bytecode 117–119)
  - `firstAngleOffset = (numWaves-1) * angleStep / 2.0 = 37.5°` (bytecode 121–134)
  - Para cada onda `k=0..3`: `angle = baseAngle - firstAngleOffset + k * angleStep` (bytecode 196–236)
- **Rotação da onda**: `setYRot(-atan2(dx, dz) * 57.29577951308232)` (bytecode 261–293)
- **Estado**: `setState(1)` (bytecode 272–275)
- **Dano**: `CMCommonConfig$Ceraunus.waveDamage` (double) convertido para float (bytecode 250–255)
- **Duração/tempo de vida**: 60 ticks fixo (bytecode 250, `bipush 60` no construtor)
- **Som**: `ModSounds.HEAVY_SMASH` volume 0.6f pitch 1.0f (bytecode 155–190)

### 4.2 Modo Anchor Throw (releaseUsing sem shift)
- **Entidade projetada**: `Player_Ceraunus_Entity` (`com.github.L_Ender.cataclysm.entity.projectile.Player_Ceraunus_Entity`, bytecode `new #187` offset 340)
- **Dano base**: `player.getAttributeValue(Attributes.ATTACK_DAMAGE)` (bytecode 352–363, `setBaseDamage`)
- **Rotação**: `shootFromRotation(player, player.getXRot(), player.getYRot(), 0.0f, 2.5f, 1.0f)` (bytecode 369–385)
- **Spawn**: `Level.addFreshEntity` (bytecode 388–394)
- **Registro de âncora**: UUID do projétil armazenado em `ModDataComponents.THROWN_ANCHOR` via `ItemStack.set()` (bytecode 397–409)

### 4.3 Manutenção de âncora (`inventoryTick`)
- **Gatilho**: tick periódico no servidor (`!level.isClientSide`, bytecode 33–34)
- **Comportamento**: se stack tem `THROWN_ANCHOR` mas a entidade referenciada não existe mais (`getThrownEntity` retorna null), remove o anchor do stack (bytecode 34–46)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset `#45`) |
| Threshold de carga mínima | 0.5 (50%) | `ldc2_w 0.5d` (bytecode 38) |
| Offset horizontal de spawn (Wave) | 2.0 blocos | `ldc2_w 2.0d` (bytecode 79, 87) |
| Número de ondas (Wave Strike) | 4 | `iconst_4` (bytecode 114) |
| Ângulo base (Wave) | `yaw + 90°` | `ldc 90.0f` (bytecode 48) |
| Step angular (Wave) | 25° | `ldc 25.0f` (bytecode 117) |
| Offset inicial (Wave) | 37.5° | `(4-1)*25/2 = 37.5` (bytecode 121–134) |
| Dano por onda | `CMCommonConfig$Ceraunus.waveDamage` (double) | `getstatic #138` (bytecode 250) |
| Tempo de vida da onda | 60 ticks | `bipush 60` (bytecode 250) |
| Velocidade do projétil (Anchor) | 2.5f | `ldc 2.5f` (bytecode 381) |
| Incerteza angular (Anchor) | 1.0f | `fconst_1` (bytecode 384) |
| Offset vertical spawn (Anchor) | nível do jogador (getY) | bytecode 373–375 |
| Cooldown | `CMCommonConfig$Ceraunus.cooldown` (int) | `getstatic #98` (bytecode 150, 403) |

### Fórmula de `getPowerForTime` (estática, `Ceraunus.getPowerForTime`)
```
f = charge / 20.0f
power = (f*f + 2.0f*f) / 3.0f
power = min(power, 1.0f)
```
(bytecode offsets 124–149 no arquivo de análise — idêntica à classe base)

## 6. Produtores / Consumidores
- **Produtor direto**: `Ceraunus.releaseUsing` (método de instância `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Produtor de ondas**: spawn 4× `Wave_Entity` via `Level.addFreshEntity` (modo Shift)
- **Produtor de projétil ancorado**: spawn 1× `Player_Ceraunus_Entity` via `Level.addFreshEntity` (modo normal)
- **Consumidor de cooldown**: `Player.getCooldowns().addCooldown` (ambos modos)
- **Produtor de som**: `Level.playSound` → `ModSounds.HEAVY_SMASH` (apenas modo Wave Strike)
- **Armazenamento de estado**: `ModDataComponents.THROWN_ANCHOR` (DeferredHolder) no `ItemStack` — guarda UUID do projétil ancorado
- **Manutenção**: `Ceraunus.inventoryTick` limpa anchor órfão
- **Configuração externa**: `CMCommonConfig$Ceraunus.cooldown`, `CMCommonConfig$Ceraunus.waveDamage`, `Attributes.ATTACK_DAMAGE` do jogador

## 7. Autoria / Estado
- **Código-fonte**: `Ceraunus.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–410 (método `releaseUsing` completo, linhas 518–761; `inventoryTick` linhas 426–461; `canAttackBlock`, `getUseAnimation`, `getUseDuration`, `getPowerForTime`, `use`, `canPerformAction`, `getThrowing`, `appendHoverText`)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Ceraunus` — conferido em `scratch/cat-analyses/ceraunus-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica no releaseUsing.
- **Integração futura**: se um sistema de perks quiser reagir ao Ceraunus, deve observar:
  1. **Wave Strike**: spawn de 4 `Wave_Entity` em leque de 25° com dano configurável (`waveDamage`), cooldown aplicado
  2. **Anchor Throw**: spawn de `Player_Ceraunus_Entity` com dano baseado em atributo do jogador, anchor UUID armazenado no stack
  3. **Limpeza de anchor**: `inventoryTick` remove anchor se entidade não existe mais
- Nenhum hook oficial exposto. `THROWN_ANCHOR` data component e `Wave_Entity`/`Player_Ceraunus_Entity` são pontos de observação somente-leitura.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Ceraunus` — método `releaseUsing` (linhas 518–761), `inventoryTick` (linhas 426–461), demais métodos.
**Arquivo de análise**: `scratch/cat-analyses/ceraunus-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.