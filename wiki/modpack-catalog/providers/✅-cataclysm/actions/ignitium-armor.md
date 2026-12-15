# Ignitium Armor — Keybind Ability (Full Set)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `5/27` — ação de equipamento supervisionada pelo provider (armadura completa)
- **Owner canônico**: `cataclysm:ignitium_helmet`, `cataclysm:ignitium_chestplate`, `cataclysm:ignitium_leggings`, `cataclysm:ignitium_boots`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ignitium_Armor`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onKeyPress` — pressionamento da tecla vinculada (`KeybindUsingArmor`) enquanto qualquer peça da armadura Ignitium está equipada
- **Interface implementada**: `KeybindUsingArmor` (offset `#11`, bytecode 10–11)
- **Verificação de conjunto completo**: `CuriosItem.hasFullSet(player, "ignitium")` (bytecode offsets 26–50)
- **Cooldown**: 200 ticks (10 segundos) via `ItemCooldowns` (bytecode offsets 62–78)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 53–54)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 53)
- **Entidade viva**: `Player` portador do conjunto completo
- **Stack**: qualquer peça do conjunto Ignitium (helmet/chestplate/leggings/boots)
- **Conjunto completo obrigatório**: `CuriosItem.hasFullSet` retorna `true` apenas se as 4 peças estiverem equipadas via Curios API
- **Cooldown ativo**: impede reativação por 200 ticks

## 4. Efeitos
### 4.1 Explosão de fogo centralizada no jogador
- **Raio da explosão**: 4.0 blocos (offset `#45`, `ldc 4.0f`)
- **Incendeia blocos**: `true` (bytecode 105)
- **Dano a entidades**: causa dano de fogo e explosão nas entidades no raio
- **Partículas cliente**: `ParticleTypes.FLAME` e `ParticleTypes.LARGE_SMOKE` no epicentro (bytecode 115–145), apenas se `level.isClientSide`
- **Som**: `SoundEvents.GENERIC_EXPLODE` volume 2.0f, pitch 1.0f (bytecode 150–158), servidor

### 4.2 Efeito de status no jogador
- **Efeito**: `ModMobEffects.IGNITIUM_EMPOWERMENT` (offset `#48`, `DeferredHolder.get()`)
- **Duração**: 600 ticks (30 segundos)
- **Amplificador**: 1 (nível II)
- **Aplicação**: `player.addEffect(new MobEffectInstance(...))` (bytecode 170–195)

### 4.3 Cooldown visual e sonoro
- **Cooldown**: `player.getCooldowns().addCooldown(this, 200)` (bytecode 200–205)
- **Som adicional**: `SoundEvents.BLAZE_SHOOT` no jogador, volume 1.0f, pitch 0.8f (bytecode 210–218)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Cooldown | 200 ticks (10s) | `ldc 200` (offset 74) |
| Raio da explosão | 4.0 blocos | `ldc 4.0f` (offset 100) |
| Incendeia blocos | `true` | `iconst_1` (offset 105) |
| Duração empowerment | 600 ticks | `ldc 600` (offset 175) |
| Amplificador empowerment | 1 (nível II) | `iconst_1` (offset 185) |
| Partícula principal | `ParticleTypes.FLAME` | `getstatic #52` (offset 120) |
| Partícula secundária | `ParticleTypes.LARGE_SMOKE` | `getstatic #55` (offset 135) |
| Som explosão | `SoundEvents.GENERIC_EXPLODE` | `getstatic #58` (offset 152) |
| Som ativação | `SoundEvents.BLAZE_SHOOT` | `getstatic #61` (offset 212) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Ignitium_Armor.onKeyPress` (método da interface `KeybindUsingArmor`, `public void onKeyPress(Player, ItemStack, SlotContext)`)
- **Validador de conjunto**: `CuriosItem.hasFullSet` (Curios API)
- **Consumidor de explosão**: `Level.explode` (dano, fogo, partículas servidor)
- **Consumidor de efeito**: `Player.addEffect` (IGNITIUM_EMPOWERMENT nível II)
- **Gerenciador de cooldown**: `ItemCooldowns.addCooldown`
- **Produtor de partículas**: `Level.addParticle` (lado cliente, `FLAME` + `LARGE_SMOKE`)
- **Produtor de som**: `Level.playSound` (servidor, `GENERIC_EXPLODE` + `BLAZE_SHOOT`)

## 7. Autoria / Estado
- **Código-fonte**: `Ignitium_Armor.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–220 (método `onKeyPress` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Ignitium_Armor` — conferido em `scratch/cat-analyses/ignitium-armor-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica nesta ativação.
- **Dependência externa**: Curios API (`top.theillusivec4.curios.api`) para verificação de conjunto completo e slots de armadura.
- **Integração futura**: se um sistema de perks quiser reagir à explosão Ignitium, deve observar `ExplosionEvent` com raio 4.0 e causa customizada, ou o efeito `IGNITIUM_EMPOWERMENT` nível II aplicado ao jogador. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Ignitium_Armor` — método `onKeyPress` (linhas 318–650 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/ignitium-armor-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.