# The Annihilator — Charged Spear (Right-Click Charge + Release Burst)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.The_Annihilator`
- **Registro**: `ModItems.THE_ANNIHILATOR` (DeferredItem)
- **Tipo**: Item arma estendendo `Cataclysm_Weapon` (que estende `SwordItem`)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `the-annihilator` — identidade única com ativação por uso direito carregado (spear charge)

## 2. Ativação
- **Gatilho principal**: `use(Level, Player, InteractionHand)` → `Player.startUsingItem(hand)` inicia uso contínuo.
- **Animação**: `UseAnim.SPEAR` (lança).
- **Duração máxima**: `getUseDuration = 72000` ticks (efetivamente ilimitado; controle real via `releaseUsing`).
- **Liberação**: `releaseUsing(ItemStack, Level, LivingEntity, int timeLeft)` — chamado ao soltar botão ou duração acabar.
- **Condição de disparo**: `timeCharged = getUseDuration - timeLeft >= 10` ticks (mínimo 0.5s de carga).
- **Efeito**: se carregado ≥ 10t, executa loop de 20 iterações spawnando projéteis `Annihilator_Projectile` em espiral (raio 0.75 × (i+1), ângulo `yRot + i * 2.5°`).
- **Cooldown**: `CMCommonConfig$Annihilator.cooldown` (config) aplicado via `ItemCooldowns.addCooldown` apenas server-side se pelo menos um projétil spawnou.
- **Som**: `ModSounds.SWORD_STOMP` (pitch 1.0, volume 1.0) ao completar carga ≥ 10t.
- **Screen shake**: `ScreenShake_Entity.ScreenShake(level, player.position(), 30.0f, 0.15f, 0, 30)` server-side.

## 3. Condições
- Requer `living instanceof Player` e não client-side para spawn/cooldown/shake/som.
- Carga mínima: 10 ticks (0.5s).
- Validação de posição para cada projétil: checa bloco sólido abaixo (`isFaceSturdy UP`) e espaço vazio no bloco alvo (`isEmptyBlock` ou `collisionShape` vazio no eixo Y); faz raycast para baixo até Y alvo ≥ Y jogador.

## 4. Efeitos
### 4.1 Right-click carregado (≥10t) → loop 20 projéteis em espiral
- Para `i = 0..19`:
  - `radius = 0.75 * (i+1)`
  - `angle = yRot + i * 2.5°` (em radianos via `Math.toRadians`)
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = floor(player.getY()) - 2` (base), ajustado para cima se bloco sólido
  - Spawna `Annihilator_Projectile` com construtor: `(Level, double x, double y, double z, float yRot, int i, int unk1, int unk2, float unk3, float unk4, boolean unk5, LivingEntity owner)`
    - Parâmetros observados no bytecode: `x, y+heightOffset, z, yRot, i, i, 0, 2.0f, 0.5f, false, player`
- Pelo menos 1 spawn bem-sucedido → cooldown + som + shake + `InteractionResultHolder.success(stack)`; senão `pass(stack)`.

### 4.2 `Annihilator_Projectile` (entidade projetil)
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Annihilator_Projectile` (inferido do construtor e registro `ModEntities`).
- Comportamento: movimento e colisão definidos na classe da entidade (fora deste contrato estático).
- Parâmetros do construtor sugerem: índice da iteração `i`, dano/escalas (`2.0f`, `0.5f`), flag booleana, owner.

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Animação uso | `getUseAnimation` | `UseAnim.SPEAR` |
| Duração máxima uso | `getUseDuration` | `72000` ticks |
| Carga mínima | bytecode `releaseUsing` | `≥ 10` ticks (0.5s) |
| Cooldown item | `CMCommonConfig$Annihilator.cooldown` | config |
| Raio espiral (iteração i) | bytecode `releaseUsing` loop | `0.75 * (i+1)` blocos |
| Incremento angular | bytecode `releaseUsing` loop | `2.5°` por iteração (`i * 2.5f`) |
| Iterações espiral | bytecode `releaseUsing` loop | `20` (i = 0..19) |
| Y base spawn | bytecode `releaseUsing` | `floor(player.getY()) - 2` |
| Som ativação | `ModSounds.SWORD_STOMP` | pitch 1.0, volume 1.0 |
| Screen shake | `ScreenShake_Entity.ScreenShake` | magnitude 30.0f, freq 0.15f, delay 0, duration 30t |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canDisableShield` | bytecode | `true` (sempre) |
| `canAttackBlock` / `getDestroySpeed` / `isCorrectToolForDrops` | bytecode | padrão de espada (teia 15.0f, SWORD_EFFICIENT 1.5f, else 1.0f) |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Annihilator_Projectile` (entidade projetil) — 20 spawnados em espiral no release carregado.
- Cooldown de item (`ItemCooldowns`) — aplicado server-side.
- Screen shake + som — server-side no release carregado bem-sucedido.

### Consumidores (outras fichas / sistemas)
- `Annihilator_Projectile` consumida pelo motor de entidades.
- Config `CMCommonConfig$Annihilator` (cooldown) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds.SWORD_STOMP` — registrado em `ModSounds`, consumido aqui.
- `ScreenShake_Entity` — entidade de efeito visual, consumida aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.The_Annihilator` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/the-annihilator-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `The_Annihilator.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$Annihilator` (config) — altera cooldown sem recompilar.
  - `ModSounds.SWORD_STOMP` — resource pack pode substituir som.
  - `Annihilator_Projectile` — entidade registrada em `ModEntities`; comportamento definido na classe da entidade.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Annihilator Mastery", parâmetros alvo seriam `cooldown`, `spiralRadiusMultiplier`, `spiralAngleIncrement`, `projectileCount`, `minChargeTicks`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.