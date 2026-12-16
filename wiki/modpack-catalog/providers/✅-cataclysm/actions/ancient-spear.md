# Ancient Spear — Charge Throw

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `1/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:ancient_spear`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ancient_Spear`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão de uso (botão direito) após carregamento
- **Animação de uso**: `UseAnim.SPEAR` (bytecode offset `#39`)
- **Duração máxima de uso**: `72000` ticks (bytecode offset `#45`, valor `72000`)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 30–31)
- **Requisito de carga mínima**: `getPowerForTime(charge) >= 0.5` (bytecode 38–39, threshold `0.5d`)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 30)
- **Entidade viva**: `Player` portador do item (cast verificado no bytecode 25–26)
- **Stack**: `ItemStack` do Ancient Spear (parâmetro `stack`)
- **Cooldown**: aplicado via `Player.getCooldowns().addCooldown(this, cooldown)` onde `cooldown` vem de `CMCommonConfig$AncientSpear.cooldown` (bytecode 214–219)

## 4. Efeitos
### 4.1 Lançamento de projétil `Player_Ancient_Spear_Entity`
- **Entidade projetada**: `com.github.L_Ender.cataclysm.entity.projectile.Player_Ancient_Spear_Entity` (bytecode `new #15` offset 47)
- **Dano base**: `player.getAttributeValue(Attributes.ATTACK_DAMAGE)` convertido para float (bytecode 63–68, `setBaseDamage`)
- **Rotação**: `yaw = player.getYRot() + 90.0f`, `pitch = player.getXRot()` (bytecode 49–58)
- **Posição de spawn**: `player.getX() + 2.0*cos(yaw)`, `player.getY()`, `player.getZ() + 2.0*sin(yaw)` (bytecode 60–78)
- **Disparo**: `shootFromRotation(player, pitch, yaw, 0.0f, 2.5f, 1.0f)` (bytecode 80–85)
- **Registro no stack**: UUID do projétil armazenado em `ModDataComponents.THROWN_ANCHOR` via `ItemStack.set()` (bytecode 97–104)

### 4.2 Som
- **Evento**: `ModSounds.HEAVY_SMASH` (bytecode `getstatic #106` offset 70)
- **Volume**: `0.6f`, **Pitch**: `1.0f` (bytecode 73–76)
- **Categoria**: `SoundSource.PLAYERS`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset `#45`) |
| Threshold de carga mínima | 0.5 (50%) | `ldc2_w 0.5d` (bytecode 38) |
| Offset de spawn horizontal | 2.0 blocos | `ldc2_w 2.0d` (bytecode 65, 73) |
| Velocidade do projétil | 2.5f | `ldc 2.5f` (bytecode 83) |
| Incerteza angular (spread) | 1.0f | `fconst_1` (bytecode 84) |
| Cooldown | `CMCommonConfig$AncientSpear.cooldown` (int) | `getstatic #100` (bytecode 216) |
| Dano base | `Attributes.ATTACK_DAMAGE` do jogador | `getstatic #114` + `invokevirtual #120` (bytecode 63–68) |

### Fórmula de `getPowerForTime` (estática, herdada de `Cataclysm_Weapon`)
```
f = charge / 20.0f
power = (f*f + 2.0f*f) / 3.0f
power = min(power, 1.0f)
```
(bytecode offsets 133–158 no arquivo de análise da classe base)

## 6. Produtores / Consumidores
- **Produtor direto**: `Ancient_Spear.releaseUsing` (método de instância `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Entidade projetada**: `Player_Ancient_Spear_Entity` (spawnada via `Level.addFreshEntity`)
- **Consumidor de cooldown**: `Player.getCooldowns().addCooldown`
- **Produtor de som**: `Level.playSound`
- **Armazenamento de estado**: `ModDataComponents.THROWN_ANCHOR` (DeferredHolder) no `ItemStack`
- **Configuração externa**: `CMCommonConfig$AncientSpear.cooldown`, `CMCommonConfig$AncientSpear` (dano base via atributo)

## 7. Autoria / Estado
- **Código-fonte**: `Ancient_Spear.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–220 (método `releaseUsing` completo, linhas 48–220 do arquivo de análise)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Ancient_Spear` — conferido em `scratch/cat-analyses/ancient-spear-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste release.
- **Integração futura**: se um sistema de perks quiser reagir ao lançamento da Ancient Spear, deve observar o spawn de `Player_Ancient_Spear_Entity` ou o cooldown aplicado ao jogador. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Ancient_Spear` — método `releaseUsing` (linhas 48–220 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/ancient-spear-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.