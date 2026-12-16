# Bloom Stone Pauldrons — Amethyst Volley

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `3/27` — ação de equipamento (armadura) supervisionada pelo provider
- **Owner canônico**: `cataclysm:bloom_stone_pauldrons`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Bloom_Stone_Pauldrons`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onKeyPacket` — pacote de rede recebido do cliente quando a keybind `CHESTPLATE_KEY_ABILITY` é pressionada (tecla configurada para peitoral)
- **Condição de execução**: apenas no cliente (`level.isClientSide == true` verificado no `inventoryTick` antes de enviar pacote; `onKeyPacket` executa no servidor via `PacketDistributor.sendToServer`)
- **Requisitos**:
  - Item deve estar equipado no slot `CHEST` (EquipmentSlot.CHEST, ordinal 6)
  - Keybind `ModKeybind.CHESTPLATE_KEY_ABILITY` deve ter `consumeClick() == true`
  - Item não deve estar em cooldown (`ItemCooldowns.isOnCooldown == false`)
- **Cooldown**: `240` ticks (12 segundos) aplicado via `Player.getCooldowns().addCooldown(item, 240)` (bytecode 235–251)

## 3. Condições
- **Lado**: servidor (o `onKeyPacket` é invocado no servidor via rede)
- **Entidade viva**: `Player` portador do item (parâmetro `player`)
- **Stack**: `ItemStack` do Bloom Stone Pauldrons equipado no peito (verificado no `inventoryTick` bytecode 42–50)
- **Slot alvo**: `EquipmentSlot.CHEST` (ordinal 6, bytecode 63–70, 169–173)

## 4. Efeitos
### 4.1 Disparo de 8 projéteis `Amethyst_Cluster_Projectile_Entity` em leque circular
- **Entidade projetada**: `com.github.L_Ender.cataclysm.entity.projectile.Amethyst_Cluster_Projectile_Entity` (bytecode `new #172` offset 148)
- **Tipo de entidade**: `ModEntities.AMETHYST_CLUSTER_PROJECTILE` (DeferredHolder, bytecode `getstatic #174`)
- **Quantidade**: 8 projéteis (loop `i = 0..7`, bytecode 33–232)
- **Posição de spawn**: círculo horizontal ao redor do jogador
  - Centro X: `player.getX() + cos(angle) * 1.0`
  - Centro Y: `player.getY() + player.getBbHeight() * 0.5`
  - Centro Z: `player.getZ() + sin(angle) * 1.0`
  - `angle = i * (PI / 4)` → 0°, 45°, 90°, ..., 315° (bytecode 40–48, 51–63, 86–94)
- **Direção do disparo**: vetor velocidade normalizado com ruído
  - `vx = cos(angle)`, `vz = sin(angle)` (bytecode 105–127)
  - Ruído vertical `vy = random.nextFloat() * 0.3` (bytecode 119–128)
  - Velocidade final: `shoot(vx*0.2 + vx, vy*0.2 + vy, vz*0.2 + vz, 0.8f, 1.0f)` → velocidade base 0.8f, inaccuracy 1.0f (bytecode 198–218)
- **Rotação**: `moveTo(sx, sy, sz, yaw = i * 11.25f, pitch = player.getXRot())` (bytecode 173–191)

### 4.2 Partículas/Visual
- Nenhuma partícula explícita no bytecode do `onKeyPacket`; projéteis carregam sua própria renderização.

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Número de projéteis | 8 | Loop `i < 8` (bytecode 35–37) |
| Ângulo entre projéteis | 45° (PI/4 rad) | `i * 3.1415927f / 4.0f` (bytecode 43–48) |
| Raio do círculo de spawn | 1.0 bloco | `fconst_1` multiplicado em cos/sin (bytecode 60–63, 91–94) |
| Offset vertical de spawn | `player.getBbHeight() * 0.5` | `ldc2_w 0.5d` (bytecode 75–78) |
| Velocidade base do projétil | 0.8f | `ldc 0.8f` (bytecode 196) |
| Inaccuracy (spread) | 1.0f | `fconst_1` (bytecode 215) |
| Ruído vertical aleatório | `random.nextFloat() * 0.3` | `ldc 0.3f` (bytecode 120–127) |
| Rotação yaw inicial por projétil | `i * 11.25f` | `ldc 11.25f` (bytecode 186–188) |
| Cooldown | 240 ticks (12s) | `sipush 240` (bytecode 248) |

## 6. Produtores / Consumidores
- **Produtor direto (cliente)**: `Bloom_Stone_Pauldrons.inventoryTick` → detecta keybind → envia `MessageArmorKey` (slot CHEST, type 6) via `PacketDistributor.sendToServer`
- **Produtor direto (servidor)**: `Bloom_Stone_Pauldrons.onKeyPacket` → spawn 8× `Amethyst_Cluster_Projectile_Entity` via `Level.addFreshEntity`
- **Consumidor de cooldown**: `Player.getCooldowns().addCooldown`
- **Entidade projetada**: `Amethyst_Cluster_Projectile_Entity` (comportamento de colisão/dano definido em sua própria classe)
- **Configuração externa**: nenhuma além do cooldown hardcoded (240) e keybind `CHESTPLATE_KEY_ABILITY`

## 7. Autoria / Estado
- **Código-fonte**: `Bloom_Stone_Pauldrons.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**:
  - `inventoryTick`: linhas 377–427 (envio de pacote)
  - `onKeyPacket`: linhas 455–589 (spawn dos 8 projéteis)
  - `getArmorTexture`: linhas 637–645 (textura: `cataclysm:textures/armor/bloom_stone_pauldrons.png`)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Bloom_Stone_Pauldrons` — conferido em `scratch/cat-analyses/bloom-stone-pauldrons-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica no keybind.
- **Integração futura**: se um sistema de perks quiser reagir à ativação do Bloom Stone Pauldrons, deve observar o spawn de `Amethyst_Cluster_Projectile_Entity` (8 projéteis em leque) ou o cooldown de 240 ticks aplicado. Nenhum hook oficial exposto; ativação via rede (`MessageArmorKey`).
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Bloom_Stone_Pauldrons` — métodos `inventoryTick`, `onKeyPacket`, `getArmorTexture`.
**Arquivo de análise**: `scratch/cat-analyses/bloom-stone-pauldrons-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.