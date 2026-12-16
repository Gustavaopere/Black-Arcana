# Astrape — Lightning Spear Throw

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `2/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:astrape`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Astrape`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `releaseUsing` — liberação do botão de uso (botão direito) após carregamento
- **Animação de uso**: `UseAnim.SPEAR` (bytecode offset `#13`)
- **Duração máxima de uso**: `72000` ticks (bytecode offset `#19`, valor `72000`)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 82–83)
- **Requisito de carga mínima**: `getPowerForTime(charge) >= 0.5` (bytecode 38–39, threshold `0.5d`)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 82)
- **Entidade viva**: `Player` portador do item (cast verificado no bytecode 7–11)
- **Stack**: `ItemStack` da Astrape (parâmetro `stack`)
- **Cooldown**: aplicado via `Player.getCooldowns().addCooldown(this, cooldown)` onde `cooldown` vem de `CMCommonConfig$Astrape.cooldown` (bytecode 274–283)
- **Som de ativação**: `ModSounds.EMP_ACTIVATED` tocado antes da verificação de lado (bytecode 61–76)

## 4. Efeitos
### 4.1 Lançamento de projétil `Lightning_Spear_Entity`
- **Entidade projetada**: `com.github.L_Ender.cataclysm.entity.projectile.Lightning_Spear_Entity` (bytecode `new #110` offset 185)
- **Direção**: vetor `lookAngle` do jogador normalizado (bytecode 86–118)
- **Rotação Y (yaw)**: `atan2(vec3.z, vec3.x) * 57.29577951308232 + 90.0f` (bytecode 120–148)
- **Rotação X (pitch)**: `-atan2(vec3.y, sqrt(vec3.x² + vec3.z²)) * 57.29577951308232` (bytecode 143–182)
- **Posição de spawn**: `lightning.getX()`, `player.getY() + 0.75`, `lightning.getZ()` (bytecode 223–243)
- **Dano base**: `CMCommonConfig$Astrape.damage` (double) convertido para float (bytecode 197–200)
- **Raio de área**: `1.0f` fixo (bytecode 255–258, `setAreaRadius`)
- **Dano de área**: `CMCommonConfig$Astrape.areaDamage` (double) convertido para float (bytecode 248–252, `setAreaDamage`)
- **Registro**: entidade adicionada via `Level.addFreshEntity` (bytecode 261–264)

### 4.2 Som de ativação
- **Evento**: `ModSounds.EMP_ACTIVATED` (bytecode `getstatic #42` offset 61)
- **Volume**: `1.0f`, **Pitch**: `0.8f` (bytecode 73–76)
- **Categoria**: `SoundSource.PLAYERS`
- **Executado no cliente e servidor** (antes da verificação `isClientSide`)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração máxima de uso | 72000 ticks | `ldc 72000` (offset `#19`) |
| Threshold de carga mínima | 0.5 (50%) | `ldc2_w 0.5d` (bytecode 38) |
| Offset vertical de spawn | 0.75 blocos | `ldc2_w 0.75d` (bytecode 235) |
| Dano base do projétil | `CMCommonConfig$Astrape.damage` (double) | `getstatic #112` (bytecode 197) |
| Dano de área | `CMCommonConfig$Astrape.areaDamage` (double) | `getstatic #138` (bytecode 248) |
| Raio de área | 1.0f | `fconst_1` (bytecode 255) |
| Cooldown | `CMCommonConfig$Astrape.cooldown` (int) | `getstatic #155` (bytecode 280) |

### Fórmula de `getPowerForTime` (estática, `Astrape.getPowerForTime`)
```
f = charge / 20.0f
power = (f*f + 2.0f*f) / 3.0f
power = min(power, 1.0f)
```
(bytecode offsets 560–584 — idêntica à de `Ancient_Spear`/classe base)

## 6. Produtores / Consumidores
- **Produtor direto**: `Astrape.releaseUsing` (método de instância `public void releaseUsing(ItemStack, Level, LivingEntity, int)`)
- **Entidade projetada**: `Lightning_Spear_Entity` (spawnada via `Level.addFreshEntity`)
- **Consumidor de cooldown**: `Player.getCooldowns().addCooldown`
- **Produtor de som**: `Level.playSound` (duas chamadas: `EMP_ACTIVATED` sempre, depois nenhum som extra no spawn)
- **Configuração externa**: `CMCommonConfig$Astrape.damage`, `CMCommonConfig$Astrape.areaDamage`, `CMCommonConfig$Astrape.cooldown`

## 7. Autoria / Estado
- **Código-fonte**: `Astrape.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–286 (método `releaseUsing` completo, linhas 381–515 do arquivo de análise)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Astrape` — conferido em `scratch/cat-analyses/astrape-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste release.
- **Integração futura**: se um sistema de perks quiser reagir ao lançamento da Astrape, deve observar o spawn de `Lightning_Spear_Entity` (com dano de área configurável) ou o cooldown aplicado ao jogador. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Astrape` — método `releaseUsing` (linhas 381–515 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/astrape-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.