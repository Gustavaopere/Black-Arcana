# Bulwark of the Flame — Blazing Charge

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `4/27` — ação de equipamento (item tipo escudo) supervisionada pelo provider
- **Owner canônico**: `cataclysm:bulwark_of_the_flame`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão de uso (botão direito) após carregamento
- **Animação de uso**: `UseAnim.BLOCK` (bytecode offset `#19`)
- **Duração máxima de uso**: `72000` ticks (bytecode offset `#25`, valor `72000`)
- **Condição de execução da carga**: apenas se `isShiftKeyDown() == true` E `isFallFlying() == false` (bytecode 35–40)
- **Condição de execução do knockback**: apenas no servidor (`level.isClientSide == false`, bytecode 179–180)

## 3. Condições
- **Lado**: servidor para efeitos de movimento/cooldown; cliente+servidor para anexo de dados (`ChargeAttachment`)
- **Entidade viva**: `Player` portador do item (cast verificado no bytecode 182–183)
- **Stack**: `ItemStack` do Bulwark of the Flame (parâmetro `stack`)
- **Cooldown**: aplicado via `Player.getCooldowns().addCooldown(this, cooldown)` onde `cooldown` vem de `CMCommonConfig$BulwarkOfTheFlame.cooldown` (bytecode 274–286)

## 4. Efeitos
### 4.1 Empurrão (knockback) direcional — "Blazing Push"
- **Condição**: jogador no chão (`onGround == true`, bytecode 160–164)
- **Vetor horizontal**: derivado da rotação do jogador (yaw/pitch)
  - `yawRad = (yaw) * 0.017453292` (graus → radianos, bytecode 53–61)
  - `pitchRad = (pitch) * 0.017453292` (bytecode 63–71)
  - `dx = -sin(yawRad) * cos(pitchRad)` (bytecode 64–68)
  - `dz = cos(yawRad) * cos(pitchRad)` (bytecode 77–93)
  - Normalização: `len = sqrt(dx² + dz²)`, `dx /= len`, `dz /= len` (bytecode 96–116)
- **Magnitude horizontal**: `3.0f * (chargeClamped / 6.0f)` onde `chargeClamped = clamp(chargeTicks, 1, 4)` (bytecode 25–32, 99–109)
- **Componente vertical**: fixo `1.1999999f` (≈1.2) aplicado via `move(SELF, Vec3(0, 1.2/2, 0))` (bytecode 167–191)
- **Aplicação**: `player.push(dx * speed, 0.0, dz * speed)` (bytecode 118–123)

### 4.2 Anexo de carga (`ChargeAttachment`) — preparação para ação posterior
- **Anexo**: `ModDataAttachments.CHARGE_ATTACHMENT` (DeferredHolder, bytecode `getstatic #93` offset 142)
- **Parâmetros definidos** (bytecode 206–266):
  - `setCharge(true)` — marca como carregado
  - `setTimer(chargeClamped * 2)` — timer em ticks (2–8)
  - `seteffectiveChargeTime(chargeClamped * 2)` — tempo efetivo de carga
  - `setknockbackSpeedIndex(chargeClamped * 2 as float)` — índice de velocidade
  - `setdamagePerEffectiveCharge(0.6f)` — dano por carga efetiva
  - `setdx(dx * 0.1f)` — componente X da direção normalizada × 0.1
  - `setdZ(dz * 0.1f)` — componente Z da direção normalizada × 0.1

### 4.3 Som
- Nenhum som explícito no `releaseUsing`; sons podem vir da entidade/projétil subsequente que consome o `ChargeAttachment`.

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset `#25`) |
| Charge ticks usados | `getUseDuration - remainingUseTicks` | bytecode 13–23 |
| Charge clamp | `clamp(charge, 1, 4)` | `Mth.clamp(charge, 1, 4)` (bytecode 25–32) |
| Fator de velocidade horizontal | `3.0f * (chargeClamped / 6.0f)` | `ldc 3.0f`, `ldc 6.0f` (bytecode 99–109) |
| Elevação vertical (move) | 1.2 / 2 = 0.6 blocos | `ldc 1.1999999f`, `ldc2_w 2.0d` (bytecode 168–186) |
| Timer do anexo | `chargeClamped * 2` ticks | `iconst_2`, `imul` (bytecode 214–218) |
| Dano por carga efetiva | 0.6f | `ldc 0.6f` (bytecode 240–244) |
| Fator de direção no anexo | 0.1f | `ldc 0.1f` (bytecode 250–254, 257–264) |
| Conversão graus→radianos | 0.017453292 (π/180) | `ldc 0.017453292f` (bytecode 56, 66, 78) |
| Cooldown | `CMCommonConfig$BulwarkOfTheFlame.cooldown` (int) | `getstatic #143` (bytecode 282) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Bulwark_of_the_flame.releaseUsing` (método de instância `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Consumidor de movimento**: `LivingEntity.push` + `LivingEntity.move`
- **Produtor de anexo**: `ChargeAttachment` (via `ModDataAttachments.CHARGE_ATTACHMENT`) — preparado para consumo por ação posterior (provavelmente um projétil ou efeito que lê o anexo)
- **Consumidor de cooldown**: `Player.getCooldowns().addCooldown`
- **Habilidade de escudo**: `canPerformAction` retorna `true` para `ItemAbilities.DEFAULT_SHIELD_ACTIONS` (bytecode 11–17) — funciona como escudo vanilla
- **Configuração externa**: `CMCommonConfig$BulwarkOfTheFlame.cooldown`

## 7. Autoria / Estado
- **Código-fonte**: `Bulwark_of_the_flame.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–287 (método `releaseUsing` completo, linhas 31–187 do arquivo de análise; `canPerformAction` linhas 11–17; `use` linhas 189–201; `appendHoverText` linhas 203–219)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — conferido em `scratch/cat-analyses/bulwark-of-the-flame-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica no releaseUsing.
- **Integração futura**: se um sistema de perks quiser reagir ao "Blazing Charge", deve observar:
  1. O knockback aplicado via `push`/`move` (vetor horizontal escalado por carga, vertical fixo 1.2)
  2. O `ChargeAttachment` anexado ao jogador com parâmetros de carga (timer, dano, direção)
  3. O cooldown de `CMCommonConfig$BulwarkOfTheFlame.cooldown`
- Nenhum hook oficial exposto. O `ChargeAttachment` é um ponto de extensão de dados somente-leitura para observação.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — método `releaseUsing` (linhas 31–187), `canPerformAction`, `use`, `appendHoverText`.
**Arquivo de análise**: `scratch/cat-analyses/bulwark-of-the-flame-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.