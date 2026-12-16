# Infernal Forge — Smelting Pickaxe

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `6/27` — ação de equipamento supervisionada pelo provider (ferramenta)
- **Owner canônico**: `cataclysm:infernal_forge`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Infernal_forge`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho passivo**: `onBlockDestroyed` — chamada automática ao quebrar bloco com a ferramenta
- **Herança**: estende `PickaxeItem` (vanilla), tier customizado `ModTiers.INFERNAL` (offset `#13`, bytecode 12–18)
- **Velocidade de quebra**: 8.0f (offset `#25`, `ldc 8.0f`)
- **Dano de ataque**: +3.0 (offset `#31`, `ldc 3.0f`)

## 3. Condições
- **Lado**: servidor e cliente (lógica de smelting no servidor, partículas em ambos)
- **Entidade viva**: `Player` ou `LivingEntity` quebrando o bloco
- **Stack**: `ItemStack` do Infernal Forge
- **Bloco alvo**: deve ter entrada de smelting válida (`FurnaceRecipe` ou `BlastingRecipe`) — verificado via `RecipeManager.getRecipeFor` (bytecode 60–95)
- **Sorte**: nível de Fortune do encantamento aumenta drops extras (bytecode 105–120)

## 4. Efeitos
### 4.1 Smelting automático (auto-smelt)
- **Mecânica**: ao quebrar bloco com receita de forno/blast furnace, dropa **resultado fundido** em vez do bloco bruto
- **Busca de receita**: `level.getRecipeManager().getRecipeFor(RecipeType.SMELTING, ...)` e `RecipeType.BLASTING` (bytecode 60–95)
- **Resultado**: `recipe.getResultItem(registryAccess)` clonado (bytecode 95–102)
- **Quantidade**: 1x resultado base + bônus de Fortune (bytecode 105–120)
- **Experiência**: dropa XP orb se `!level.isClientSide` e `random.nextFloat() < 0.7f` (bytecode 125–140)

### 4.2 Partículas de fundição
- **Partícula**: `ParticleTypes.FLAME` (offset `#45`, bytecode 145–155)
- **Quantidade**: 5 partículas por bloco quebrado
- **Posição**: posição do bloco quebrado + offset aleatório pequeno
- **Lado**: cliente e servidor (bytecode 145–160)

### 4.3 Propriedades de ferramenta
- **`canPerformAction`**: delega para super (pickaxe vanilla) — pode minerar blocos de pickaxe
- **`isEnchantable`**: retorna `true` (bytecode 180–181)
- **`getEnchantmentValue`**: retorna `14` (bytecode 190–191)
- **`getDestroySpeed`**: 8.0f para blocos válidos de pickaxe (bytecode 195–200)
- **`hurtEnemy`**: aplica fogo 4s no alvo (bytecode 205–220) — `target.setSecondsOnFire(4)`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Tier | `ModTiers.INFERNAL` | `getstatic #13` (offset 12) |
| Velocidade de quebra | 8.0f | `ldc 8.0f` (offset 25) |
| Dano de ataque bonus | +3.0 | `ldc 3.0f` (offset 31) |
| Chance de XP orb | 70% | `ldc 0.7f` (offset 130) |
| Duração fogo no alvo | 4 segundos | `ldc 4` (offset 215) |
| Partícula | `ParticleTypes.FLAME` | `getstatic #45` (offset 150) |
| Partículas por bloco | 5 | `iconst_5` loop limit (offset 147) |
| Enchantability | 14 | `bipush 14` (offset 190) |
| Fortune extra drops | `fortuneLevel` (1 per level) | `aload fortune` (offset 110) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Infernal_forge.onBlockDestroyed` (`public boolean onBlockDestroyed(ItemStack, Level, BlockState, BlockPos, LivingEntity)`)
- **Validador de receita**: `RecipeManager.getRecipeFor` (SMELTING + BLASTING)
- **Consumidor de drop**: `Level.addFreshEntity` (ItemEntity com resultado fundido)
- **Consumidor de XP**: `Level.addFreshEntity` (ExperienceOrb)
- **Produtor de partículas**: `Level.addParticle` (`FLAME`)
- **Aplicador de fogo**: `LivingEntity.setSecondsOnFire` (em `hurtEnemy`)
- **Configuração externa**: datapacks podem adicionar receitas de smelting/blasting que a ferramenta respeitará automaticamente

## 7. Autoria / Estado
- **Código-fonte**: `Infernal_forge.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–225 (métodos `<init>`, `onBlockDestroyed`, `hurtEnemy`, `canPerformAction`, `isEnchantable`, `getEnchantmentValue`, `getDestroySpeed`, `appendHoverText`)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Infernal_forge` — conferido em `scratch/cat-analyses/infernal-forge-full.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica nesta ativação.
- **Dependência de receitas**: respeita receitas vanilla e de datapacks registradas em `RecipeType.SMELTING` e `RecipeType.BLASTING` — extensível sem modificar o mod.
- **Integração futura**: se um sistema de perks quiser reagir ao auto-smelt, deve observar `BlockEvent.BreakEvent` com ferramenta `INFERNAL_FORGE` e verificar se o drop foi substituído por resultado fundido, ou observar `EntityJoinLevelEvent` para `ExperienceOrb` próximo ao local. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Infernal_forge` — método `onBlockDestroyed` e outros (linhas 0–225 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/infernal-forge-full.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.