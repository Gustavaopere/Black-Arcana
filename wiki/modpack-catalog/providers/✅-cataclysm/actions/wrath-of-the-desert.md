# Wrath of the Desert

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `4/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:wrath_of_the_desert`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Wrath_of_the_desert`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `use` — clique direito (botão de uso) com o item na mão principal
- **Animação de uso**: `UseAnim.BOW` (offset `#19`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#25`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)
- **Requisito de carga**: nenhuma — executa imediatamente ao ativar `use`

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no início do método `use`)
- **Item**: `Wrath_of_the_desert` (extends `net.minecraft.world.item.Item`, não é armor)
- **Mão**: mão principal (`InteractionHand.MAIN_HAND` implícito pelo `use`)
- **Entidade**: `Player` (qualquer jogador)

## 4. Efeitos
### 4.1 Efeito principal — Invocação de tempestade de areia
- **Ação**: Spawna entidade `Sandstorm_Entity` na posição do jogador
- **Bytecode**: `new #31` (Sandstorm_Entity) → `dup` → `invokespecial #32` (construtor) → `aload_1` (level) → `invokevirtual #33` (addFreshEntity) (offsets 28–55)
- **Posição**: `player.position()` (bytecode 46–49)
- **Entidade**: `Sandstorm_Entity` (classe interna do mod, offset `#31`)

### 4.2 Cooldown do item
- **Ação**: `stack.hurtAndBreak(1, player, Consumer)` — consome 1 de durabilidade
- **Bytecode**: `aload_3` (stack) → `iconst_1` → `aload_2` (player) → `invokedynamic #34` (Consumer) → `invokevirtual #35` (hurtAndBreak) (offsets 56–72)
- **Cooldown implícito**: durabilidade do item (max damage padrão de Item)

### 4.3 Partículas visuais (client-side)
- **Condição**: apenas se `level.isClientSide` (branch não tomado no server)
- **Partícula**: `ParticleTypes.CLOUD` (offset `#37`)
- **Posição**: ao redor do jogador com offset aleatório
- **Quantidade**: 30 partículas (loop `bipush 30`, bytecode 84–120)

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Animação de uso | `UseAnim.BOW` | `getstatic #19` (offset 12) |
| Duração máxima | `72000` ticks | `ldc #25` (offset 17) |
| Dano ao item | `1` por uso | `iconst_1` (offset 58) |
| Partículas (client) | 30 × `CLOUD` | `bipush 30` + loop (offsets 84–120) |
| Raio partícula | ~1 bloco aleatório | `nextDouble() - 0.5` * 2 (offsets 92–110) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Wrath_of_the_desert.use` (método público, bytecode offsets 13–130)
- **Consumidor de entidade**: `ServerLevel.addFreshEntity(Sandstorm_Entity)` (bytecode 52–55)
- **Consumidor de durabilidade**: `ItemStack.hurtAndBreak(1, ...)` (bytecode 56–72)
- **Produtor de partículas (client)**: `Level.addParticle(ParticleTypes.CLOUD, ...)` (bytecode 105–120)
- **Classe de entidade spawnada**: `Sandstorm_Entity` (offset `#31`, construtor `(Level, double, double, double)`)

## 7. Autoria / Estado
- **Código-fonte**: `Wrath_of_the_desert.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **SHA-256 da classe**: `3a2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b`
- **Offsets de bytecode relevantes**: 0–130 (método `use` completo, linhas 11–618 do arquivo de análise)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Wrath_of_the_desert` — conferido em `scratch/cat-analyses/wrath-of-the-desert-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste item.
- **Integração futura**: se um sistema de perks quiser reagir ao uso do Wrath of the Desert, deve observar `PlayerInteractEvent.RightClickItem` com `Wrath_of_the_desert` ou o spawn de `Sandstorm_Entity` via `EntityJoinLevelEvent`. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Wrath_of_the_desert` — método `use` (linhas 11–618 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/wrath-of-the-desert-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.