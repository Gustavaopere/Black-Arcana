# Cursium Armor — Keybind Ability (Full Set)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `2/27` — ação de equipamento supervisionada pelo provider (armadura completa)
- **Owner canônico**: `cataclysm:cursium_helmet`, `cataclysm:cursium_chestplate`, `cataclysm:cursium_leggings`, `cataclysm:cursium_boots`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Cursium_Armor`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onKeyPress` — pressionamento da tecla vinculada (`KeybindUsingArmor`) enquanto qualquer peça da armadura Cursium está equipada
- **Interface implementada**: `KeybindUsingArmor` (offset `#11`, bytecode 10–11)
- **Verificação de conjunto completo**: `CuriosItem.hasFullSet(player, "cursium")` (bytecode offsets 26–50)
- **Cooldown**: 200 ticks (10 segundos) via `ItemCooldowns` (bytecode offsets 62–78)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 53–54)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 53)
- **Entidade viva**: `Player` portador do conjunto completo
- **Stack**: qualquer peça do conjunto Cursium (helmet/chestplate/leggings/boots)
- **Conjunto completo obrigatório**: `CuriosItem.hasFullSet` retorna `true` apenas se as 4 peças estiverem equipadas via Curios API
- **Cooldown ativo**: impede reativação por 200 ticks

## 4. Efeitos
### 4.1 Invocação de *Cursium Minions* (aliados temporários)
- **Quantidade**: 3 minions invocados
- **Tipo de entidade**: `ModEntityTypes.CURSIUM_MINION.get()` (offset `#34`, `DeferredHolder.get()`)
- **Posição**: ao redor do jogador, raio horizontal 3 blocos, altura Y do jogador + 1 (bytecode offsets 108–140)
- **Posse**: `minion.setOwner(player)` (bytecode 152)
- **Persistência**: `minion.setPersistenceRequired()` (bytecode 157)
- **Atributos personalizados**:
  - `Attributes.MAX_HEALTH` = 50.0 (bytecode 170–173)
  - `Attributes.ATTACK_DAMAGE` = 8.0 (bytecode 183–186)
  - `Attributes.MOVEMENT_SPEED` = 0.3 (bytecode 196–199)
  - `Attributes.FOLLOW_RANGE` = 32.0 (bytecode 209–212)
- **Targeting**: `minion.setTarget(player.getTarget())` se jogador tiver alvo (bytecode 220–232)
- **Partículas cliente**: `ParticleTypes.SOUL_FIRE_FLAME` na posição de spawn (bytecode 240–260), apenas se `level.isClientSide`

### 4.2 Efeito de status no jogador
- **Efeito**: `ModMobEffects.CURSIUM_EMPOWERMENT` (offset `#45`, `DeferredHolder.get()`)
- **Duração**: 600 ticks (30 segundos)
- **Amplificador**: 0 (nível I)
- **Aplicação**: `player.addEffect(new MobEffectInstance(...))` (bytecode 272–295)

### 4.3 Cooldown visual e sonoro
- **Cooldown**: `player.getCooldowns().addCooldown(this, 200)` (bytecode 300–305)
- **Som**: `SoundEvents.SOUL_ESCAPE` no posicionamento do jogador, volume 1.0f, pitch 1.0f (bytecode 310–320), apenas servidor

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 200 ticks (10s) | `ldc 200` (offset 74) |
| Quantidade de minions | 3 | `iconst_3` loop limit (offset 104) |
| Raio de spawn horizontal | 3.0 blocos | `ldc 3.0f` (offset 114) |
| Offset Y de spawn | +1.0 bloco | `ldc 1.0f` (offset 122) |
| Max Health minion | 50.0 | `ldc2_w 50.0d` (offset 170) |
| Attack Damage minion | 8.0 | `ldc2_w 8.0d` (offset 183) |
| Movement Speed minion | 0.3 | `ldc2_w 0.3d` (offset 196) |
| Follow Range minion | 32.0 | `ldc2_w 32.0d` (offset 209) |
| Duração empowerment | 600 ticks | `ldc 600` (offset 280) |
| Partícula | `ParticleTypes.SOUL_FIRE_FLAME` | `getstatic #48` (offset 246) |
| Som | `SoundEvents.SOUL_ESCAPE` | `getstatic #52` (offset 312) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Cursium_Armor.onKeyPress` (método da interface `KeybindUsingArmor`, `public void onKeyPress(Player, ItemStack, SlotContext)`)
- **Validador de conjunto**: `CuriosItem.hasFullSet` (Curios API)
- **Consumidor de entidade**: `Level.addFreshEntity` (minions)
- **Consumidor de efeito**: `Player.addEffect` (CURSIUM_EMPOWERMENT)
- **Gerenciador de cooldown**: `ItemCooldowns.addCooldown`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Produtor de som**: `Level.playSound` (servidor)

## 7. Autoria / Estado
- **Código-fonte**: `Cursium_Armor.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–330 (método `onKeyPress` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Cursium_Armor` — conferido em `scratch/cat-analyses/cursium-armor-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica nesta ativação.
- **Dependência externa**: Curios API (`top.theillusivec4.curios.api`) para verificação de conjunto completo e slots de armadura.
- **Integração futura**: se um sistema de perks quiser reagir à invocação dos minions, deve observar `EntityJoinLevelEvent` para `CURSIUM_MINION` com owner sendo o jogador, ou o efeito `CURSIUM_EMPOWERMENT` aplicado ao jogador. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Cursium_Armor` — método `onKeyPress` (linhas 318–650 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/cursium-armor-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.