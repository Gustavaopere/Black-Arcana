# Gauntlet of Bulwark — Charge (Right-Click Bow Charge + Dash Release)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Bulwark`
- **Registro**: `ModItems.GAUNTLET_OF_BULWARK` (DeferredItem)
- **Tipo**: Item arma estendendo `Cataclysm_Weapon` (que estende `SwordItem`)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `gauntlet-of-bulwark-charge` — modo de ativação por uso direito carregado (bow charge + dash), distinto do `gauntlet-of-bulwark-blazing-push` (left-click melee carregado)

## 2. Ativação
- **Gatilho principal**: `use(Level, Player, InteractionHand)` → `Player.startUsingItem(hand)` inicia uso contínuo.
- **Animação**: `UseAnim.BOW` (arco).
- **Duração máxima**: `getUseDuration = 72000` ticks (efetivamente ilimitado; controle real via `releaseUsing`).
- **Condição de bloqueio (shield off-hand)**: se a mão oposta tem escudo com `ItemAbilities.SHIELD_BLOCK` e esse escudo **não** está em cooldown → `InteractionResultHolder.fail(stack)` (cancela uso do Bulwark).
- **Execução de carga**: caso não bloqueado → `startUsingItem` + `consume` (inicia animação de arco).
- **Tick de carga (`onUseTick`)**: a cada tick, mas efeito especial exatamente quando `timeCharged == 20` ticks (1s de carga):
  - Raio de busca: AABB inflado 4.5 blocos ao redor do jogador.
  - Para cada `LivingEntity` na área (exceto jogadores invulneráveis):
    - Aplica efeito `ModEffect.EFFECTBLAZING_BRAND` por 40 ticks (2s).
    - Se entidade no chão (`onGround == true`): empurra para longe do jogador (knockback horizontal) com força `1.5 / distância`.
- **Liberação (`releaseUsing`)**: chamado ao soltar botão ou duração acabar.
- **Condição de dash**: `timeCharged >= 20` ticks (1s mínimo) **E** jogador **não** está sneaking (`isShiftKeyDown`) **E** **não** está voando com elytra (`isFallFlying`).
- **Carga efetiva (clamp)**: `effectiveCharge = clamp(timeCharged, 1, 5)` ticks.
- **Dash**: vetor horizontal calculado do `yRot`/`xRot` do jogador → normalizado → multiplicado por `3.0 * (effectiveCharge / 6.0)` → `player.push(dx, 0, dz)`.
- **Elevação no chão**: se `onGround` → `move(SELF, Vec3(0, 1.2/2, 0))` = 0.6 blocos para cima.
- **Data attachment `ChargeAttachment`** (setado no player):
  - `setCharge(true)`
  - `setTimer(effectiveCharge * 2)`
  - `seteffectiveChargeTime(effectiveCharge * 2)`
  - `setknockbackSpeedIndex(effectiveCharge * 0.35)`
  - `setdamagePerEffectiveCharge(1.2)`
  - `setdx(dx * 0.5)`
  - `setdZ(dz * 0.5)`
- **Cooldown**: `CMCommonConfig$GauntletOfBulwark.cooldown` (config) aplicado via `ItemCooldowns.addCooldown` apenas server-side se dash executou.
- **Partículas (client-side, durante carga)**: 20 partículas `FLAME` em círculo (raio 0.2, variação angular) na posição do jogador + 1 bloco Y.

## 3. Condições
- **Right-click**: requer item na mão, não bloqueado por shield off-hand com `SHIELD_BLOCK` disponível e sem cooldown.
- **Efeito de carga (20t)**: server-side para efeitos/knockback; client-side para partículas.
- **Dash no release**: requer `timeCharged >= 20t`, `!isShiftKeyDown()`, `!isFallFlying()`, `living instanceof Player`.
- **Validação de alvos no tick 20**: `LivingEntity` no raio 4.5 blocos, não jogador invulnerável.

## 4. Efeitos
### 4.1 Tick de carga (exatamente em 20 ticks de carga)
- **Efeito de status**: `ModEffect.EFFECTBLAZING_BRAND` (40 ticks = 2s) em todas as entidades vivas no raio 4.5 blocos (exceto jogadores invulneráveis).
- **Knockback radial**: entidades no chão recebem `push(dx, 0, dz)` onde vetor = `(entidade - jogador).normalize() * (1.5 / distância)` — empurra para fora do jogador.
- **Partículas visuais** (client): 20 `ParticleTypes.FLAME` em círculo ao redor do jogador (raio base 0.2 + ruído 0.05–0.1).

### 4.2 Release carregado (≥20t) → Dash + ChargeAttachment
- **Dash horizontal**: `player.push(dx, 0, dz)` com:
  - `dx = -sin(yaw) * cos(pitch) * speed`
  - `dz = -sin(pitch) * speed`
  - `speed = 3.0 * (effectiveCharge / 6.0)` onde `effectiveCharge = clamp(rawCharge, 1, 5)`
- **Pulo leve**: se `onGround` → `move(SELF, Vec3(0, 0.6, 0))`.
- **ChargeAttachment** (persiste no player para uso posterior por outros sistemas):
  - `charge = true`
  - `timer = effectiveCharge * 2` (ticks)
  - `effectiveChargeTime = effectiveCharge * 2` (ticks)
  - `knockbackSpeedIndex = effectiveCharge * 0.35`
  - `damagePerEffectiveCharge = 1.2`
  - `dx = dash_dx * 0.5`
  - `dZ = dash_dz * 0.5`
- **Cooldown item**: `CMCommonConfig$GauntletOfBulwark.cooldown` (config) server-side.

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Animação uso | `getUseAnimation` | `UseAnim.BOW` |
| Duração máxima uso | `getUseDuration` | `72000` ticks |
| Bloqueio por shield off-hand | `use` bytecode | escudo com `SHIELD_BLOCK` + sem cooldown → falha |
| Tick de efeito de carga | `onUseTick` | `timeCharged == 20` (exatamente) |
| Raio busca entidades | `onUseTick` | `4.5` blocos (AABB inflado) |
| Efeito aplicado | `onUseTick` | `ModEffect.EFFECTBLAZING_BRAND`, 40 ticks |
| Knockback radial força | `onUseTick` | `1.5 / distância` (horizontal, para fora) |
| Partículas client | `onUseTick` | 20× `FLAME`, raio `0.2 + rand(-0.05, 0.05)`, círculo completo |
| Carga mínima dash | `releaseUsing` | `≥ 20` ticks |
| Clamp carga efetiva | `releaseUsing` | `clamp(rawCharge, 1, 5)` |
| Velocidade dash base | `releaseUsing` | `3.0` |
| Fator velocidade por carga | `releaseUsing` | `effectiveCharge / 6.0` |
| Elevação no chão | `releaseUsing` | `0.6` blocos (`1.2/2`) |
| ChargeAttachment.timer | `releaseUsing` | `effectiveCharge * 2` |
| ChargeAttachment.effectiveChargeTime | `releaseUsing` | `effectiveCharge * 2` |
| ChargeAttachment.knockbackSpeedIndex | `releaseUsing` | `effectiveCharge * 0.35` |
| ChargeAttachment.damagePerEffectiveCharge | `releaseUsing` | `1.2` (fixo) |
| ChargeAttachment.dx / dZ | `releaseUsing` | `dash_dx * 0.5`, `dash_dz * 0.5` |
| Cooldown item | `CMCommonConfig$GauntletOfBulwark.cooldown` | config |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canDisableShield` | bytecode | `true` (sempre) |
| `canAttackBlock` | bytecode | `true` (survival), `false` (creative) |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- Efeito `EFFECTBLAZING_BRAND` (40t) em entidades no raio 4.5b no tick 20 de carga.
- Knockback radial em entidades no chão no tick 20.
- Dash horizontal + elevação 0.6b no release (≥20t).
- `ChargeAttachment` no player (dados para consumo posterior).
- Cooldown de item (`ItemCooldowns`) — server-side no release com dash.
- Partículas `FLAME` (client-side) durante carga.

### Consumidores (outras fichas / sistemas)
- `ModEffect.EFFECTBLAZING_BRAND` — efeito registrado em `ModEffect`, consumido aqui.
- `ChargeAttachment` — attachment de dados do mod (`ModDataAttachments.CHARGE_ATTACHMENT`); outros sistemas do mod leem `charge`, `timer`, `dx`, `dZ`, `knockbackSpeedIndex`, `damagePerEffectiveCharge` para comportamento contínuo (fora deste contrato estático).
- `CMCommonConfig$GauntletOfBulwark` (cooldown) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds` — não usado diretamente neste modo (sem som de ativação/carga/release no bytecode).
- `ItemCooldowns` — sistema vanilla/NeoForge.
- Escudo off-hand — verifica `ItemAbilities.SHIELD_BLOCK` e cooldown do escudo.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.Gauntlet_of_Bulwark` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/gauntlet-of-bulwark-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `Gauntlet_of_Bulwark.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2. Esta ficha cobre apenas o modo **Charge** (right-click); o modo **Blazing Push** (left-click) está em `gauntlet-of-bulwark-blazing-push.md`.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$GauntletOfBulwark` (config) — altera cooldown sem recompilar.
  - `ModEffect.EFFECTBLAZING_BRAND` — efeito registrado; resource pack/data pack pode alterar.
  - `ChargeAttachment` — attachment de dados interno do mod (`ModDataAttachments.CHARGE_ATTACHMENT`); outros mods poderiam ler (read-only) via `LivingEntity.getData`.
  - `ItemAbilities.SHIELD_BLOCK` — verificação padrão NeoForge de escudo.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Bulwark Charge Mastery", parâmetros alvo seriam `cooldown`, `chargeTickThreshold`, `chargeRadius`, `blazingBrandDuration`, `radialKnockbackStrength`, `dashSpeedBase`, `dashSpeedPerCharge`, `maxEffectiveCharge`, `verticalBoost`, `chargeAttachmentParams`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.