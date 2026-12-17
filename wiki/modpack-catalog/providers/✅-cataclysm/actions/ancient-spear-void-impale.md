# Ancient Spear — Void Impale (claim ausente em 3.33 — alias)

## 1. Identidade
- **Provider**: `cataclysm` (L_Ender's Cataclysm)
- **Versão do artefato**: `3.33` (NeoForge, Minecraft 1.21.1, mod id `cataclysm`)
- **Artefato pinned no ledger**: SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, SHA-256 `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`, 73375667 bytes
- **Raiz semântica**: `1/27` — **alias da raiz `ancient-spear`** (mesmo owner, mesmo item)
- **Owner canônico**: `cataclysm:ancient_spear` (idêntico a `ancient-spear.md`)
- **Classe JVM**: `com.github.L_Ender.cataclysm.items.Ancient_Spear`
- **Estado da ficha**: `CATALOGADO` — resolução de claim: **mecanismo "void impale" ausente na 3.33**; contrato real documentado em `ancient-spear.md` (lançamento de vendaval)

## 2. Ativação
- **Claim original (rejeitado)**: gatilho `releaseUsing` (botão direito pós-carga), animação `UseAnim.SPEAR`, duração de uso 72000 ticks, tag NBT `Cooldown`.
- **Realidade 3.33 (bytecode)**: a classe `Ancient_Spear` (dump completo, 13 métodos) **não possui** `releaseUsing` nem nenhum uso do botão direito; o gatilho efetivo é o dispatch `ILeftClick.onLeftClick` via `PlayerInteractEvent.LeftClickEmpty` (`ServerEventHandler.onPlayerInteract2`) + callback vanilla `Item#hurtEnemy`, ambos condicionados à carga de ataque (`getAttackStrengthScale(0.5f) > 0.9f`). Detalhes: `ancient-spear.md`, seções 2–3.
- **Conclusão**: a ativação "void impale" não existe; a ativação real é a do contrato sandstorm.

## 3. Condições
- Mesmas condições do contrato real (servidor, carga > 0.9, estase inibe clique esquerdo): ver `ancient-spear.md` seção 3.
- Não há condição adicional de "void" no bytecode 3.33.

## 4. Efeitos
- **Efeito "void impale" (claim rejeitado)**: `N/A` — ausente na 3.33.
  - Não existe entidade `Player_Ancient_Spear_Entity` nem qualquer entidade de lança "void": zero ocorrências de `VOID_SPEAR` no corpus javap de 351 classes e nas seções de registro `ModItems`/`ModEntities` (registrados apenas `ancient_spear`, `sandstorm_in_a_bottle`, `sandstorm_projectile`, etc.).
  - `Sandstorm_Projectile.STATE` é um flag de spawn/despawn de animação (0/1) — não há estado "void" no contrato do projétil (evidência: `scratch/sandstorm_proj.txt`, construtor e `tick`).
- **Efeito real**: lançamento de `Sandstorm_Projectile` (dano default 6.0 via `CMCommonConfig$AncientSpear.sandstormdamage`), durabilidade −1 por lançamento: ver `ancient-spear.md` seção 4.
- **Ausências comprovadas (escopo exato)**:
  - No dump completo da classe `Ancient_Spear`: 0 ocorrências de `releaseUsing`, `UseAnim`, `getUseDuration`, tag NBT `Cooldown` (verificação 2026-12-16).
  - No corpus de 351 classes: `VOID_SPEAR` e `Player_Ancient_Spear_Entity` → 0 hits (não existe entidade de lança "void").
  - `releaseUsing`/`UseAnim` existem em ~20 outras classes de arma do provider; `THROWN_ANCHOR` apenas em `Ceraunus`; `HEAVY_SMASH` (som `heavy_smash`) em Ceraunus/Brontes — **nenhum** desses contratos está na `Ancient_Spear`.

## 5. Parâmetros / Fórmulas
- Nenhum parâmetro "void" existe na 3.33.
- Parâmetros do contrato real (sandstorm): ver `ancient-spear.md` seção 5.

## 6. Produtores / Consumidores
- Idênticos ao contrato real (`ancient-spear.md` seção 6): produtor = evento `LeftClickEmpty` / callback `hurtEnemy`; consumidor = `Sandstorm_Projectile` + durabilidade + `ANCIENT_METAL_INGOT` (reparo).

## 7. Autoria / Estado
- **Código-fonte**: `Ancient_Spear.java` do JAR 3.33 (dump: `scratch/cat-analyses/ancient-spear-full.txt`, 766 linhas).
- **Evidência SHA-exata**: artefato pinned SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`; JAR físico é reempacote 3.33 (divergência de container apenas; classes byte-idênticas).
- **Estado**: claim resolvido como **ausente na versão 3.33**; ficha funciona como alias documentado da raiz `ancient-spear`. Sem efeito mutador homologado (fail-closed, `NO_MUTATION`).

## 8. Interoperabilidade / Boundary
- Nenhum surface "void" para integrar: a única surface observável desta raiz é o spawn de `cataclysm:sandstorm_projectile` (ver `ancient-spear.md` seção 8).
- **Clean-room**: apenas documentação própria + evidência mínima de ausência (tokens não encontrados); nenhum asset ou implementação redistribuído.

---

**Comandos reproduzíveis**:
- `javap -classpath "<jar>" -p -s -c com.github.L_Ender.cataclysm.items.Ancient_Spear` → ausência de `releaseUsing`/`Cooldown`/`UseAnim` (dump completo, 13 métodos).
- Busca de tokens no corpus (2026-12-16, `Select-String` em `scratch/cat-analyses-extra/all-classes.txt`): `VOID_SPEAR` → 0; `Player_Ancient_Spear_Entity` → 0; `releaseUsing`/`UseAnim` → somente em outras classes de arma (não na `Ancient_Spear`); `THROWN_ANCHOR` → somente `Ceraunus`; `HEAVY_SMASH` → `ModSounds` + Ceraunus/Brontes.
- No dump da classe: `Select-String -Path scratch/cat-analyses/ancient-spear-full.txt -Pattern "releaseUsing|UseAnim|getUseDuration|Cooldown"` → 0 resultados.
- Seções de registro: `scratch/moditems_entities.txt` (extrator `scratch/get_moditems.py`): `ModItems` (`ancient_spear`), `ModEntities` (`sandstorm_projectile`, `cursed_sandstorm`, …), `ILeftClick`, `Cataclysm_Weapon`.

**Data da certificação**: 2026-12-16.
