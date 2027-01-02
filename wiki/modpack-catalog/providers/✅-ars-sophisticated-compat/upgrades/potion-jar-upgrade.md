# Potion Jar Upgrade (`arssophisticatedcompat:potion_jar_upgrade`)

- **Provider:** Ars Sophisticated Compat (`arssophisticatedcompat`)
- **Versão do mod:** 0.3.0
- **Minecraft/Loader:** Minecraft 1.21.1 / NeoForge (`[21.1,21.2)`)
- **Artefato físico auditado:** `arssophisticatedcompat-0.3.0.jar`
- **SHA-1:** `7cc6c1e1d92d109230f68b6a63dc4bfb13c245a6`
- **SHA-256:** `113286F68BE4B1EF239A82602E4D11FDC0BE43DB3949227684E235CC789E687A`
- **Tamanho:** 68871 bytes
- **Proveniência (identidade de release):** modlist local `C:\Users\gusta\Desktop\Minecraft 1.21.1\MODS_PATH.txt` + `mods.toml` interno + mapeamento local/CurseForge File ID 8653384 (mesmo filename/SHA-1). Re-download/byte-compare independente não executado nesta sessão.
- **Escopo da prova:** contrato técnico estático por bytecode/recurso exato do JAR físico; sem runtime QA, sem mutação de código/mod.

## Identidade e registro
- **ID:** `arssophisticatedcompat:potion_jar_upgrade` (`ModItems.POTION_JAR_UPGRADE`).
- **Classe item:** `com.samir.arssophisticatedcompat.upgrade.PotionJarUpgradeItem` extends `UpgradeItemBase<PotionJarUpgradeWrapper>`.
- **Wrapper:** `com.samir.arssophisticatedcompat.upgrade.PotionJarUpgradeWrapper` implements `ITickableUpgrade`, `IStackableContentsUpgrade`.
- **Type:** factory `PotionJarUpgradeWrapper::new`. Limite 1 por storage. Container `PotionJarUpgradeContainer`.
- **Receita:** `data/arssophisticatedcompat/recipe/potion_jar_upgrade.json` (shapeless: template + ars_nouveau:potion_jar + source_gem + gold_ingot + brewing_stand).

## Comportamento observado (bytecode)
- **Capacidade:** `BASE_CAPACITY_TICKS=24000`. Efetiva = `stackSizeMultiplier * 24000` (teto Integer.MAX_VALUE quando multiplier >= 89478.48529166667). `getStackMultiplier()` = `max(1.0, stackSizeMultiplier)`.
- **Persistência:** `POTION_CONTENTS` (vanilla) + `ModDataComponents.POTION_DURATION` (INT) + `AUTO_CONSUME` (BOOLEAN, default true).
- **Tick (servidor, 20 ticks, habilitado):** (1) `loadPotionFromBackpack`: varre inventário por `POTION/SPLASH_POTION/LINGERING_POTION` com contents e duração estocável>0; aceita se `canMix` (vazio ou mesmo perfil) e `stored+storable <= capacity`; extrai 1, grava conteúdo se vazio, soma duração, devolve `glass_bottle` (insere ou dropa). (2) Se portador é `LivingEntity` e autoConsume ativo e há duração, `maintainEffects`.
- **Duração estocável:** menor duração entre efeitos não-instantâneos com duração>0; 0 se nenhum válido.
- **Mixagem:** mesmo perfil = mesmos efeitos (effect holder, amplifier, ambient, visible, showIcon), mesma contagem.
- **Manutenção:** reaplica se efeito ausente, amplificador menor, ou mesmo amplificador com duração <= 220 ticks. Aplica com duração `min(240, stored+20)`, ambient=false, preservando visible/showIcon/amplifier. Depois reduz duração armazenada em 20.
- **Limpeza:** ao chegar a 0 remove `POTION_DURATION` e `POTION_CONTENTS`.

## Parâmetros/fórmulas
- Base 24000 ticks; escala por stack multiplier. Refresh: limiar 220 ticks, aplica 240/`stored+20`, consome 20 por ciclo.
- `getMinimumMultiplierRequired()` = `max(1, ceil(storedDuration/24000.0))`.

## Condições/limites/fail-closed
- No-op cliente/desabilitado. Não mistura perfis diferentes. Não carrega além da capacidade. Só LivingEntity recebe efeitos.

## Interoperabilidade
- Consome poções do inventário da mochila; devolve garrafa. Sem hook mutador próprio (NO_MUTATION).

## Evidência
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.PotionJarUpgradeItem`
- `javap -private -classpath arssophisticatedcompat-0.3.0.jar -c com.samir.arssophisticatedcompat.upgrade.PotionJarUpgradeWrapper`
- Receita/lang/model/tag.

## Limitações
- Sem runtime QA. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
