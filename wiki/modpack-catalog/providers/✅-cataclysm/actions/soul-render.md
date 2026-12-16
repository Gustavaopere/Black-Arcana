# Soul Render — Dual-Action Greatsword (Left-Click Melee + Right-Click Charged Soul Beam)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.Soul_Render`
- **Registro**: `ModItems.SOUL_RENDER` (DeferredItem)
- **Tipo**: Item arma corpo a corpo estendendo `Cataclysm_Weapon` (que estende `SwordItem`)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `soul-render` — identidade única com dois modos de ativação independentes (ataque esquerdo carregado + uso direito carregado)

## 2. Ativação
### 2.1 Ataque esquerdo carregado (melee)
- **Gatilho**: `hurtEnemy(ItemStack, LivingEntity attacker, LivingEntity target)` — chamado automaticamente pelo motor quando o jogador acerta um alvo vivo com o item na mão principal.
- **Condição de carga**: `attacker.getAttackStrengthScale(0.5f) >= 0.9f` (verificado via `isCharged` privado).
- **Comportamento**: se carregado, invoca `launchSoulBeam(ItemStack, LivingEntity attacker, LivingEntity target)`; depois delega para `super.hurtEnemy` (dano base da espada).
- **Cooldown**: nenhum cooldown de item nativo no left-click; limitação natural pela mecânica de ataque do jogo (attack speed / attackStrengthScale).

### 2.2 Uso direito carregado (beam projetado)
- **Gatilho**: `use(Level, Player, InteractionHand)` → `Player.startUsingItem(hand)` inicia o uso contínuo.
- **Animação**: `UseAnim.SPEAR` (lança).
- **Duração máxima**: `getUseDuration = 72000` ticks (effectivamente ilimitado; controle real via `releaseUsing`).
- **Liberação**: `releaseUsing(ItemStack, Level, LivingEntity, int timeLeft)` — chamado quando o jogador solta o botão ou duração acaba.
- **Condição de disparo**: `timeCharged = getUseDuration - timeLeft >= 60` ticks (3 segundos de carga mínima).
- **Efeito**: se carregado ≥ 60t, executa loop de 20 iterações spawnando `Soul_Beam_Entity` em espiral (raio 2.25 × (i+1), ângulo `yRot + i * 1.5°`).
- **Cooldown**: `CMCommonConfig$SoulRender.cooldown` (config, default 100 ticks = 5s) aplicado via `ItemCooldowns.addCooldown` apenas server-side se pelo menos um beam spawnou.
- **Som**: `ModSounds.SOUL_RENDER` (pitch 1.0, volume 1.0) ao completar carga ≥ 60t.

## 3. Condições
- **Left-click**: requer `attacker instanceof Player` e `isCharged(player, stack) == true` (attackStrengthScale ≥ 0.9 em 0.5f).
- **Right-click**: requer `living instanceof Player`, não client-side para spawn/cooldown, carga ≥ 60t.
- **Alvo do beam**: `Soul_Beam_Entity` recebe `target` (pode ser null se chamado de left-click sem alvo direto); o beam persegue/entidade se target não-nulo.
- **Validação de posição**: `spawnSoulBeam` checa bloco sólido abaixo (isFaceSturdy UP) e espaço vazio no bloco alvo (isEmptyBlock ou collisionShape vazio no eixo Y); faz raycast para baixo até Y alvo ≥ Y jogador.

## 4. Efeitos
### 4.1 Left-click carregado → `launchSoulBeam`
- Spawna **1** `Soul_Beam_Entity` na posição do atacante (copyPosition), com:
  - `creatorEntityUUID = attacker.getUUID()`
  - `fromEntityID = attacker.getId()`
  - `toEntityID = target.getId()` (se target não-nulo)
  - `progress = 0f`
  - Dano: `CMCommonConfig$SoulRender.beamDamage` (double → float, default config)
  - `piercing = true`
  - `targetEntity = target` (pode ser null)
- Retorna `true` se spawnou, `false` caso contrário.

### 4.2 Right-click carregado (≥60t) → loop 20 beams em espiral
- Para `i = 0..19`:
  - `radius = 2.25 * (i+1)`
  - `angle = yRot + i * 1.5°` (em radianos)
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = floor(player.getY()) - 2` (base), ajustado para cima se bloco sólido
  - Spawna `Soul_Beam_Entity` com mesmo construtor do left-click, mas `targetEntity = null` (beam livre).
- Pelo menos 1 spawn bem-sucedido → cooldown + som + `InteractionResultHolder.success(stack)`; senão `pass(stack)`.

### 4.3 `Soul_Beam_Entity` (entidade projetil)
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Soul_Beam_Entity`
- Comportamento: persegue `targetEntity` se definido; caso contrário, move-se em linha reta.
- Dano aplicado onImpact/hurt: `beamDamage` (config), `piercing = true` (atravessa múltiplas entidades).
- Lifetime e movimento definidos na classe da entidade (fora do escopo deste contrato estático).

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| `attackStrengthScale` threshold | bytecode `isCharged` | `≥ 0.9f` em escala 0.5f |
| Carga mínima right-click | bytecode `releaseUsing` | `≥ 60` ticks (3s) |
| Duração máxima uso | `getUseDuration` | `72000` ticks |
| Animação uso | `getUseAnimation` | `UseAnim.SPEAR` |
| Cooldown item | `CMCommonConfig$SoulRender.cooldown` | config (default 100t / 5s) |
| Dano do beam | `CMCommonConfig$SoulRender.beamDamage` | config (double → float) |
| Raio espiral (iteração i) | bytecode `releaseUsing` loop | `2.25 * (i+1)` blocos |
| Incremento angular | bytecode `releaseUsing` loop | `1.5°` por iteração (`i * 1.5f`) |
| Iterações espiral | bytecode `releaseUsing` loop | `20` (i = 0..19) |
| Y base spawn | bytecode `releaseUsing` | `floor(player.getY()) - 2` |
| Som ativação | `ModSounds.SOUL_RENDER` | pitch 1.0, volume 1.0 |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canDisableShield` | bytecode | `true` (sempre) |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Soul_Beam_Entity` (entidade projetil) — spawnada por `launchSoulBeam` (left/right).
- Cooldown de item (`ItemCooldowns`) — aplicado server-side no right-click carregado.
- Screen shake / som — apenas right-click carregado bem-sucedido.

### Consumidores (outras fichas / sistemas)
- `Soul_Beam_Entity` consumida pelo motor de entidades (movimento, colisão, dano).
- Config `CMCommonConfig$SoulRender` (cooldown, beamDamage) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds.SOUL_RENDER` — registrado em `ModSounds`, consumido aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.Soul_Render` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/soul-render-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `Soul_Render.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$SoulRender` (config) — altera cooldown e dano sem recompilar.
  - `ModSounds.SOUL_RENDER` — resource pack pode substituir som.
  - `Soul_Beam_Entity` — entidade registrada em `ModEntities`; comportamento de colisão/dano definido na classe da entidade (fora deste contrato).
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Soul Render Mastery", os parâmetros alvo seriam `beamDamage`, `cooldown`, `spiralRadiusMultiplier`, `spiralAngleIncrement`, `minChargeTicks`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.