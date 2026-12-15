# Gauntlet of Guard — Shield Ward

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `3/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_guard`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `use` (botão direito) → inicia `onUseTick` periódico enquanto `use` ativo
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 341–342)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 355–356)
- **Condição de execução do tick**: apenas no servidor (`level.isClientSide == false`, bytecode 492–493)
- **Verificação de shield na mão oposta**: `ItemStack.canPerformAction(SHIELD_BLOCK)` na mão que NÃO segura o Gauntlet (bytecode 386–388)
- **Cooldown do shield**: verifica `ItemCooldowns.isOnCooldown` do shield na mão oposta (bytecode 390–394); se em cooldown, cancela uso (`InteractionResultHolder.fail`)

## 3. Condições
- **Lado**: servidor apenas para lógica de knockback (`level.isClientSide` verificado no bytecode offset 492); partículas apenas cliente (offset 493–577)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `livingEntityIn`)
- **Stack**: `ItemStack` do Gauntlet of Guard (parâmetro `stack`)
- **Shield na mão oposta**: obrigatório para ativar — deve ser item com ability `SHIELD_BLOCK` e não estar em cooldown
- **Nenhum custo de recurso** (mana, durabilidade) consumido no tick; cooldown pertence ao shield

## 4. Efeitos
### 4.1 Empurrão radial (knockback) contínuo em entidades hostis
- **Alvo**: todas as `LivingEntity` num raio esférico de **11.0 blocos** do portador (offset `#68`, bytecode 437–448)
- **Filtro**: ignora jogadores em modo criativo/invulneráveis (`Abilities.invulnerable`, bytecode 463–468)
- **Vetor**: do portador para o alvo, normalizado, escalado por **0.1** (bytecode 480–483)
- **Aplicação**: subtrai vetor escalado do `deltaMovement` do alvo (`LivingEntity.setDeltaMovement`, bytecode 484–490)
- **Frequência**: a cada tick de uso (`onUseTick` chamado periodicamente)

### 4.2 Partículas cliente (visual)
- **Partícula**: `ParticleTypes.PORTAL` (offset `#181`, bytecode 568–569)
- **Quantidade**: 3 partículas por tick (loop `i < 3`, bytecode 147–312)
- **Posição**: aleatória em cubo de 0.5 blocos ao redor do portador (offsets 187–266)
- **Velocidade**: componentes aleatórios pequenos (offsets 266–270)
- **Condição**: apenas se `level.isClientSide` (bytecode 493)

### 4.3 Propriedades de combate
- **`canDisableShield`**: retorna `true` (bytecode 647–648) — pode desativar shield do alvo ao atacar
- **`isEnchantable`**: retorna `true` (bytecode 664–665)
- **`getEnchantmentValue`**: retorna `16` (bytecode 678–679)
- **`canAttackBlock`**: retorna `true` apenas se jogador **não** for criativo (bytecode 691–697)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Raio de busca (AABB) | 11.0 blocos | `ldc2_w 11.0d` (offset 437) |
| Força do knockback (escala) | 0.1 | `ldc2_w 0.1d` (offset 480) |
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset 355) |
| Partícula | `ParticleTypes.PORTAL` | `getstatic #181` (offset 568) |
| Partículas por tick | 3 | `iconst_3` loop limit (offset 149) |
| Espalhamento partícula X/Z | ±0.25 blocos | `ldc2_w 0.25d` (offsets 193, 229) |
| Offset Y partícula | +0.0 a +1.0 (float) | `nextFloat()` (offset 215) |
| Velocidade partícula | ±0.125 * rand | `ldc2_w 0.125d` (offset 269) |
| Enchantability | 16 | `bipush 16` (offset 678) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Guard.onUseTick` (`public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Validador de shield**: `ItemStack.canPerformAction(ItemAbilities.SHIELD_BLOCK)` + `ItemCooldowns.isOnCooldown`
- **Consumidor de movimento**: `LivingEntity.setDeltaMovement` (knockback aplicado aos alvos)
- **Produtor de partículas**: `Level.addParticle` (lado cliente, `PORTAL`)
- **Consumidor de cooldown**: `ItemCooldowns` do shield na mão oposta
- **Configuração externa**: nenhuma para esta ação; cooldown e durabilidade pertencem ao shield

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Guard.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 336–648 (métodos `getUseAnimation`, `getUseDuration`, `use`, `onUseTick`, `canDisableShield`, `isEnchantable`, `getEnchantmentValue`, `canAttackBlock`, `appendHoverText`)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — conferido em `scratch/cat-analyses/gauntlet-of-guard-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste tick.
- **Dependência de shield**: requer item com `ItemAbilities.SHIELD_BLOCK` na mão oposta (ex: shield vanilla, shields de outros mods compatíveis com NeoForge).
- **Integração futura**: se um sistema de perks quiser reagir ao "Shield Ward", deve observar alterações no `deltaMovement` de entidades no raio 11 blocos durante uso contínuo, ou a presença de partículas `PORTAL`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — métodos `onUseTick`, `use`, `getUseAnimation`, `getUseDuration` (linhas 336–648 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-guard-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.