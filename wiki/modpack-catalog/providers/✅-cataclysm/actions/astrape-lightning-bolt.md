# Astrape — Lightning Bolt (nome incorreto / sem ação independente no 3.33)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33`
- **Artefato pinned no ledger**: SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, SHA-256 `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`, 73375667 bytes
- **Owner canônico**: `cataclysm:astrape`
- **Classe JVM inspecionada**: `com.github.L_Ender.cataclysm.items.Astrape`
- **Estado da ficha**: `CATALOGADO` (ausência/alias documentado; sem raiz semântica independente)

## 2. Ativação
- **NÃO VERIFICADO como ação separada**. No bytecode 3.33 de `Astrape.releaseUsing` (381–555), a única ação de liberação é: tocar `ModSounds.EMP_ACTIVATED` e, no servidor, spawnar `Lightning_Spear_Entity` (veja `astrape.md` / `astrape-lightning-spear.md`). Não há ramificação por agachamento, não há ray trace de 64 blocos, não há spawn de `LightningBolt` vanilla.

## 3. Condições
- N/A como ação independente. As condições reais do lançamento são as de `astrape.md` (Player, carga >= 0.5, servidor para spawn, cooldown config após spawn bem-sucedido).

## 4. Efeitos
- N/A como ação independente. Nenhum efeito "lightning bolt" separado foi localizado no bytecode de `Astrape`.
- **Evidência de ausência (escopo declarado)**:
  - (a) `Astrape.releaseUsing` completo (bytecode 0–286) não referencia `EntityType.LIGHTNING_BOLT`, não referencia `isShiftKeyDown`, não escreve NBT `Cooldown`, não usa `UseAnim.BOW`, não referencia `ModMobEffects.SHOCK` e não aplica dano em AABB de 4 blocos — ver `scratch/cat-analyses/astrape-full.txt` (677 linhas).
  - (b) Busca no corpus de 351 classes (`scratch/cat-analyses-extra/all-classes.txt`): `LIGHTNING_BOLT` = 0 ocorrências; `isShiftKeyDown` não aparece em `Astrape` (ocorrências do corpus pertencem a outras classes, ex. `CMCommonConfig`/outros itens; nenhuma no método `Astrape.releaseUsing`). O efeito de raio real é mediado por `Lightning_Spear_Entity` + `Lightning_Storm_Entity`/`Lightning_Area_Effect_Entity`.

## 5. Parâmetros / Fórmulas
- N/A. Os parâmetros reais (damage 11.0, areaDamage 2.0, cooldown 60, radius 1.0f, power threshold 0.5) estão em `astrape.md`.

## 6. Produtores / Consumidores
- Nenhum produtor/consumidor separado. O fluxo real é `Astrape.use` → `releaseUsing` → `Lightning_Spear_Entity`.

## 7. Autoria / Estado
- **Evidência**: dump SHA-exato `scratch/cat-analyses/astrape-full.txt`; corpus `all-classes.txt`.
- **Estado**: ficha de correção/ausência. A versão anterior desta ficha continha alegações não sustentadas pelo bytecode 3.33 e foi substituída por esta constatação reproduzível.

## 8. Interoperabilidade / Boundary
- **Contrato mutador**: nenhum.
- **Nota**: não criar perk/trigger baseado em "lightning bolt" separado do Astrape; usar a raiz real `astrape-lightning-spear` / entidade `Lightning_Spear_Entity`.

---
**Comandos reproduzíveis:**
- `javap -classpath "<jar>" -private -c -s com.github.L_Ender.cataclysm.items.Astrape` → `scratch/cat-analyses/astrape-full.txt`
- Busca corpus: `Select-String -Path scratch/cat-analyses-extra/all-classes.txt -Pattern 'LIGHTNING_BOLT|isShiftKeyDown'` (0 / sem match em Astrape.releaseUsing).

**Data da certificação**: 2026-12-16.
