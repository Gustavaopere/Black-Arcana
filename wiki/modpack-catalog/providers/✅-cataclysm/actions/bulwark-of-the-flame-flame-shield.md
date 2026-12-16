# Bulwark of the Flame — Flame Shield

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **SHA-1 físico**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Raiz semântica**: `9/27` — ação de equipamento supervisionada pelo provider
- **Owner canônico**: `cataclysm:bulwark_of_the_flame`
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame`
- **Estado da ficha**: `CATALOGADO` (contrato técnico estático nível 2 certificado)

## 2. Ativação
- **Gatilho**: `onUseTick` — tick periódico enquanto o jogador segura *use* (botão direito) com o item na mão principal
- **Animação de uso**: `UseAnim.BLOCK` (offset `#7`, bytecode 12–13)
- **Duração máxima de uso**: `72000` ticks (offset `#13`, bytecode 17–18)
- **Condição de execução**: apenas no servidor (`level.isClientSide == false`, bytecode 26–27)

## 3. Condições
- **Lado**: servidor apenas (`level.isClientSide` verificado no bytecode offset 26)
- **Entidade viva**: `LivingEntity` portador do item (parâmetro `entity`)
- **Stack**: `ItemStack` do Bulwark of the Flame (parâmetro `stack`)
- **Nenhum custo de recurso** consumido neste tick

## 4. Efeitos
### 4.1 Aplicação de *Flame Shield* (status effect) ao portador
- **Alvo**: o próprio portador (`entity`)
- **Efeito**: `ModMobEffects.FLAME_SHIELD.get()` (offset `#15`, `DeferredHolder.get()`)
- **Duração**: **1 tick** (bytecode 63: `iconst_1`)
- **Amplificador**: `0` (nível I)
- **Bytecode**: construção de `MobEffectInstance` nos offsets 53–71, `entity.addEffect` no offset 74

### 4.2 Explosão de fogo ao soltar *use*
> **Nota**: A explosão de fogo é disparada no `releaseUsing` (não no `onUseTick`). O `onUseTick` apenas mantém o efeito *Flame Shield* ativo enquanto o jogador segura *use*.

**Ver `bulwark-of-the-flame-fire-explosion.md` para o contrato completo do release.**

## 5. Parâmetros / Fórmulas (onUseTick)
| Parâmetro | Valor | Origem |
|---|---|---|
| Duração do efeito Flame Shield | 1 tick | `iconst_1` (offset 63) |
| Amplificador do efeito | 0 | `iconst_0` (offset 67) |
| Efeito aplicado | `ModMobEffects.FLAME_SHIELD` | `getstatic #15` (offset 56) |

## 6. Produtores / Consumidores
- **Produtor direto**: `Bulwark_of_the_flame.onUseTick` (método `public void onUseTick(Level, LivingEntity, ItemStack, int)`)
- **Consumidor de efeito**: `LivingEntity.addEffect` → `MobEffectInstance(FLAME_SHIELD, 1, 0)`
- **Configuração externa**: nenhuma

## 7. Autoria / Estado
- **Código-fonte**: `Bulwark_of_the_flame.java` (compilado no JAR exato)
- **Hash do JAR**: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce` (SHA-1)
- **Offsets de bytecode relevantes**: 0–80 (método `onUseTick` completo)
- **Validação**: `javap -classpath <jar> -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — conferido em `scratch/cat-analyses/bulwark-of-the-flame.txt`
- **Certificação**: nível 2 (contrato técnico estático)

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: **nenhum**
- **Integração futura**: observar `FLAME_SHIELD` effect no portador durante uso contínuo; explosão de fogo separada no release.
- **Clean-room**: ficha baseada exclusivamente em bytecode do JAR original.

---

**Evidência de compilação**: `javap -classpath "L_Ender's Cataclysm 1.21.1-3.33.jar" -private -c com.github.L_Ender.cataclysm.items.Bulwark_of_the_flame` — método `onUseTick` (linhas 48–80 do arquivo de análise).
**Arquivo de análise**: `scratch/cat-analyses/bulwark-of-the-flame.txt` (SHA-1 do JAR conferido).
**Data da certificação**: 2026-12-15.