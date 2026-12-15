# Gauntlet of Bulwark — Blazing Push

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `1/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_bulwark`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Bulwark`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onUseTick` — tick periódico enquanto o jogador segura *use* (botão direito) com o item na mão principal
- **Animação de uso**: `UseAnim.BOW` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)
- **Requisito de carga**: nenhuma — executa a cada tick enquanto `use` estiver ativo

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 26)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Gauntlet of Bulwark (parâmetro `stack`)
- **Nenhum custo de recurso** (mana, durabilidade, cooldown) consumido neste tick; o cooldown é aplicado apenas no `releaseUsing` (ação irmã "Charge")

## 4. Efeitos
### 4.1 Aplicação de *Blazing Brand* (status effect)
- **Alvo**: todas as `LivingEntity` hostis (`!entity.isAlliedTo(target)`) num raio esférico de **4.5 blocos** do portador
- **Efeito**: `ModMobEffects.BLAZING_BRAND` (offset `#18`, `DeferredHolder.get()`)
- **Duração**: **40 ticks** (2 segundos)
- **Amplificador**: `0` (nível I)
- **Bytecode**: loop em `level.getEntitiesOfClass` (offset 53–102), `addEffect` com `MobEffectInstance` construída nos offsets 76–97

### 4.2 Empurrão (knockback) radial
- **Vetor**: do portador para o alvo, normalizado, escalado por **0.5**
- **Componente vertical**: fixo em **0.5** (elevação leve)
- **Aplicação**: `target.knockback(0.5, dx, dz)` (bytecode offsets 108–140)
- **Partículas cliente**: `ParticleTypes.FLAME` no posicionamento do alvo (offsets 145–176), apenas se `level.isClientSide`

## 5. Parâmetros / Fórmulas
| Parâmetro | Valor | Origem |
|---|---|---|
| Raio de busca (AABB) | 4.5 blocos | `new AABB(px-4.5, py-4.5, pz-4.5, px+4.5, py+4.5, pz+4.5)` (bytecode 37–52) |
| Duração Blazing Brand | 40 ticks | `ldc 40` (offset 83) |
| Força do knockback | 0.5 | `ldc 0.5f` (offset 114) |
| Elevação vertical do knockback | 0.5 | `ldc 0.5f` (offset 127) |
| Amplificador do efeito | 0 | `iconst_0` (offset 91) |
| Partícula | `ParticleTypes.FLAME` | `getstatic #30` (offset 151) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Bulwark.onUseTick` (método estático de instância, `public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Consumidor de efeito**: `MobEffectInstance` → `LivingEntity.addEffect`
- **Consumidor de knockback**: `LivingEntity.knockback`
- **Produtor de partículas**: `Level.addParticle` (lado cliente)
- **Configuração externa**: nenhuma para esta ação; cooldown pertence à ação irmã "Charge"

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Bulwark.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–180 (método `onUseTick` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Bulwark` — conferido em `scratch/cat-analyses/gauntlet-of-bulwark.txt`
- **Certificação**: nível 2 (contrato técnico estático) — identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria e boundary de integração documentados com evidência SHA-exata

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum** — esta ficha descreve comportamento somente-leitura do provider. Black Arcana não replica, não estende e não injeta lógica neste tick.
- **Integração futura**: se um sistema de perks quiser reagir ao "Blazing Push", deve observar `MobEffectInstance` de `BLAZING_BRAND` aplicado a entidades hostis no raio 4.5, ou o evento de knockback. Nenhum hook oficial exposto.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original; nenhum asset, localização ou implementação redistribuída.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Bulwark` — método `onUseTick` (linhas 48–180 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-bulwark.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.