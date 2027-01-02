# Sophisticated Backpacks: Ars Compat - functional contract

Status: `EXACT PHYSICAL JAR AUDITED (0.3.0) / UPGRADE COMPAT BRIDGE / 9 OBJECTS / 0 STANDALONE SPELL-GLYPH-RITUAL IDENTITIES / NO_MUTATION / RUNTIME QA FAIL-CLOSED`

Escopo: contrato técnico estático do JAR físico `arssophisticatedcompat-0.3.0.jar` (SHA-1 `7cc6c1e1d92d109230f68b6a63dc4bfb13c245a6`). Não é contrato de runtime in-game.

## 1. Superfície do provider

O mod registra 9 itens (1 template + 8 upgrades), 1 creative tab, 4 data components e 3 abas de GUI client-side. Não registra spells/glyphs/rituais/blocos/entidades/efeitos/mixins/payloads de rede.

- Autoridade de Source: Ars Nouveau (`ISourceTile`, `SourceUtil`, `SourceJarTile`).
- Autoridade de mochila/inventário/upgrades/persistência: Sophisticated Backpacks/Core (`IStorageWrapper`, `UpgradeHandler`, stack multiplier, ItemStack upgrade storage).
- Este provider: ponte de conversão/armazenamento/consumo entre os dois.

## 2. Objetos

| Objeto | ID | Papel | Ficha |
|---|---|---|---|
| Magic Backpack Upgrade Template | `arssophisticatedcompat:magic_backpack_upgrade_template` | Ingrediente de crafting | [upgrades/magic-backpack-upgrade-template.md](upgrades/magic-backpack-upgrade-template.md) |
| Source Storage Upgrade | `arssophisticatedcompat:source_storage_upgrade` | Armazena/transfere Source; escala por Stack Upgrades | [upgrades/backpack-source-storage-upgrade.md](upgrades/backpack-source-storage-upgrade.md) |
| Agronomic Sourcelink Upgrade | `arssophisticatedcompat:agronomic_sourcelink_upgrade` | Converte crops/seeds/saplings/magic plants em Source | [upgrades/agronomic-sourcelink-upgrade.md](upgrades/agronomic-sourcelink-upgrade.md) |
| Alchemical Sourcelink Upgrade | `arssophisticatedcompat:alchemical_sourcelink_upgrade` | Converte poções em Source por efeitos | [upgrades/alchemical-sourcelink-upgrade.md](upgrades/alchemical-sourcelink-upgrade.md) |
| Mycelial Sourcelink Upgrade | `arssophisticatedcompat:mycelial_sourcelink_upgrade` | Converte comida em Source por nutrição | [upgrades/mycelial-sourcelink-upgrade.md](upgrades/mycelial-sourcelink-upgrade.md) |
| Volcanic Sourcelink Upgrade | `arssophisticatedcompat:volcanic_sourcelink_upgrade` | Converte combustível em Source por burn time | [upgrades/volcanic-sourcelink-upgrade.md](upgrades/volcanic-sourcelink-upgrade.md) |
| Vitalic Sourcelink Upgrade | `arssophisticatedcompat:vitalic_sourcelink_upgrade` | Converte produtos de mob em Source | [upgrades/vitalic-sourcelink-upgrade.md](upgrades/vitalic-sourcelink-upgrade.md) |
| Enchanter's Upgrade | `arssophisticatedcompat:enchanters_upgrade` | Repara item encantado usando Source armazenado | [upgrades/enchanters-upgrade.md](upgrades/enchanters-upgrade.md) |
| Potion Jar Upgrade | `arssophisticatedcompat:potion_jar_upgrade` | Armazena duração de poção e mantém efeitos | [upgrades/potion-jar-upgrade.md](upgrades/potion-jar-upgrade.md) |

## 3. Invariantes observados

- Source Storage: `BASE_CAPACITY=10000`, `TRANSFER_RATE=1000`, modos `INPUT/BOTH/OUTPUT`, capacidade = `max(1, stackSizeMultiplier) * 10000` (teto int max).
- Sourcelinks: tick a cada 20 ticks; 1 item por ciclo; só consome quando capacidade de destino >= valor calculado; destinos = SourceStorage upgrades locais + SourceJarTiles em raio ±5 blocos (ServerLevel).
- Enchanter's: 20 ticks; `SOURCE_PER_DURABILITY=25`; repara 1 durabilidade por ciclo; requer item danificado+encantado+filtro.
- Potion Jar: 20 ticks; base 24000 ticks escalada; mistura só mesmo perfil de efeitos; refresh ao <=220 ticks restantes; aplica `min(240, stored+20)` e consome 20.

## 4. Não-objetivos / limites

- Sem contratos de runtime/QA físico.
- Sem prova de compatibilidade com todas as versões de Ars Nouveau/Sophisticated além das deps declaradas no mods.toml.
- Sem hook mutador homologado para perks; integração externa é futura e deve ser fail-closed.
- Sem afirmação de equivalência binária por re-download independente.
