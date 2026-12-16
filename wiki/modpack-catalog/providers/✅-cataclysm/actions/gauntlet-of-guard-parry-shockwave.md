# Gauntlet of Guard — Parry Shockwave

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `3/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:gauntlet_of_guard`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onUseTick` — tick periódico enquanto o jogador segura *use* (botão direito) com o item na mão principal
- **Animação de uso**: `UseAnim.BLOCK` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 26)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Gauntlet of Guard (parâmetro `stack`)
- **Nenhum custo de recurso** consumido neste tick

## 4. Efeitos
### 4.1 Aplicação de *Parry* (status effect) ao portador
- **Alvo**: o próprio portador (`entity`)
- **Efeito**: `ModMobEffects.PARRY.get()` (offset `#15`, `DeferredHolder.get()`)
- **Duração**: **1 tick** (bytecode 63: `iconst_1`)
- **Amplificador**: `0` (nível I)
- **Bytecode**: construção de `MobEffectInstance` nos offsets 53–71, `entity.addEffect` no offset 74

### 4.2 Shockwave radial (knockback + dano) ao soltar *use*
> **Nota**: O shockwave é disparado no `releaseUsing` (não no `onUseTick`). O `onUseTick` apenas mantém o efeito *Parry* ativo enquanto o jogador segura *use*.

**Ver `gauntlet-of-guard-release-shockwave.md` para o contrato completo do release.**

## 5. Parâmetros / Fórmulas (onUseTick)
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração do efeito Parry | 1 tick | `iconst_1` (offset 63) |
| Amplificador do efeito | 0 | `iconst_0` (offset 67) |
| Efeito aplicado | `ModMobEffects.PARRY` | `getstatic #15` (offset 56) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Gauntlet_of_Guard.onUseTick` (método `public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Consumidor de efeito**: `LivingEntity.addEffect` → `MobEffectInstance(PARRY, 1, 0)`
- **Configuração externa**: nenhuma

## 7. Autoria / Estado
- **Código-fonte**: `Gauntlet_of_Guard.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–80 (método `onUseTick` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — conferido em `scratch/cat-analyses/gauntlet-of-guard.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar `PARRY` effect no portador durante uso contínuo; shockwave separado no release.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Gauntlet_of_Guard` — método `onUseTick` (linhas 48–80 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/gauntlet-of-guard.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.