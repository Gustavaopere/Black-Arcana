# Fechamento técnico Nível 2 — Apothic Compat 2.0.2

Revisão 2026-12-09. Ciclo N2 posterior ao inventário integrado [PR #152](https://github.com/Gustavaopere/Black-Arcana/pull/152), merge `bdf5271c265b5f40ee5a9e7695c7d71374a4c31c`. O índice anterior tinha 0/0 fichas observadas e nenhum certificado; não equivalia a universo vazio. Motivo objetivo do novo ciclo: duas mecânicas pertinentes sem ficha individual/certificado e lacuna causal do consumidor host 8.8.0 e do resultado no-op.

## Identidade e autoridade

- Modlist [revisão ebc94bc](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob `5886f09c5e89dc556f402de26edd017e20c705be`, linha de tabela #032: Apothic Category Compat, `apothic_compat-2.0.2.jar`, 2.0.2. [Dossiê pinado](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Armor%2C%20Tools%2C%20and%20Weapons%20%2B%20Bug%20Fixes/%E2%9C%85-apothic-category-compat%20v2.0.2.md) fornece SHA-1 histórico `868506b8367be2c155acde0ef186b5a3e6ba8db9`. Não confundir com Apothic Compats.
- [Release GitHub](https://github.com/Nightwielder23/apothic-category-compat/releases/tag/v2.0.2-neoforge-1.21.1), asset `apothic_compat-2.0.2.jar`, digest publisher SHA-256 `eaee4ee2be65b95fe10ee749dc2d023b90fb63338825f5ba0b697124f42295de`; [CF 8219980](https://www.curseforge.com/minecraft/mc-mods/apothic-category-compat/files/8219980) identificado na prova anterior.
- Fonte `Nightwielder23/apothic-category-compat@cebf69a37f8c6573fc0c0295e627f4636e7bd026`; versão em gradle.properties 2.0.2, Minecraft 1.21.1, NeoForge build 21.1.230; dependência Apotheosis [8.5,9), NeoForge [21.1.0,), metadata JavaFML [4,), MIT. NeoForge declarado atual 21.1.250 (#001), distinto da versão de build e do snapshot histórico 21.1.248. Host declarado 8.8.0 (#030), fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. 2.1.0 não instalada. SHA-1 histórico não é hash recalculado; digest da release é do publisher, não da cópia local. Sem download binário nesta sessão (DNS do ambiente indisponível); grau permitido pelo manifesto `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`.
- Base Black Arcana `729852304718ef64447b1733a73f90893e76b77e`. Fontes e dossiês antigos preservados. Não houve alteração de runtime.

## Universo e critérios

Consulta recursiva da árvore oficial pinada (20 blobs, resposta não truncada): 4 Java, 1 metadata NeoForge, 1 recurso de data map, 1 pack.mcmeta, restante build/Gradle/docs/licença/CI. Nenhum mixin, registry de itens/entidades/spells/glyphs/rituais/efeitos/afixos, mana, pacote ou recurso próprio de combate. As classes dão origem apenas às duas mecânicas abaixo; comandos, parser, record, callbacks e 13 entradas de mesma semântica são componentes, não novos objetos. Todas as 13 chaves enumeradas na ficha, inclusive três condicionais por dependência, sem excluir a prova declarativa. Modlist pinada declara Alex's Caves Continued #019 1.0.10, Alex's Mobs Continued #021 2.1.13, Born in Chaos #084 1.7.6 e Cataclysm #368 3.33; não inferir IDs do registry a partir de nomes. Nenhum top-level Undergarden/Twilight Forest encontrado no dossiê histórico; a aplicação real continua condicional. Ausência de magias próprias permanece 0 (não equivale a 0 mecanismos).

| Ficha | Raiz semântica | Estado |
|---|---|---|
| [affix-blacklist.md](affix-blacklist.md) | filtro de candidatos de afixos por configuração/lifecycle | contrato estático concluído |
| [loot-category-overrides.md](loot-category-overrides.md) | data map de classificação dos 13 itens, mesmo consumidor | contrato estático concluído |

Universo N2: 2 mecanismos/2 fichas, +0 magias e +0 objetos de outros providers; 2/2 contratos da fonte declarada, hooks 0/2, QA 0/2. Sem homologação mutadora. As regras de categoria por item são individualmente rastreáveis na tabela, não treze magias ou armas adicionadas. A aplicação live condicionada por datapack, presença de IDs, registry real e reflexão está separada da semântica estática. Nenhum objeto de 2.1.0 incluído.

## Blobs de evidência verificados nesta sessão

Todos os caminhos relativos ao commit oficial. Git blob SHA-1, não SHA de JAR:

| Caminho | Blob |
|---|---|
| `src/main/java/com/nightwielder/apothiccompat/ApothicCompat.java` | `d7d28895e7fc572bccc82075366c8348a2d2321d` |
| `src/main/java/com/nightwielder/apothiccompat/command/ReloadCommand.java` | `e46c500d154634c29245e4a9edfee9830e082ea9` |
| `src/main/java/com/nightwielder/apothiccompat/compat/AffixBlacklist.java` | `cf56f3916e648f8b937f3f22bcc0a9224e9e393f` |
| `src/main/java/com/nightwielder/apothiccompat/config/ApothicCompatConfig.java` | `2dd3f23ac6057024d2b150d8c5391f5d23a03628` |
| `src/main/resources/data/apotheosis/data_maps/item/loot_category_overrides.json` | `3ca5eea5c95368b25293b7f7f172ad4de3f66b97` |
| `src/main/resources/META-INF/neoforge.mods.toml` | `ac35066bfcd24fbacf225b3b7db63ab42f8c0636` |
| `gradle.properties` | `b7a689fa06226e27b3528ec02b32516692fcefde` |

Host fonte 8.8.0: `affix/AffixRegistry.java` blob `de3f47b7d888ccc2780697725d84e74dbaed2975`, `affix/AffixHelper.java` `50ac0fa4a9fbe99f241c9b114f2703ed6f3fe3ed`, `loot/LootController.java` `21587136a1725c66677d76e3b3906acaeaa43379`, `loot/LootCategory.java` `ad198894e7937b776f5cb21f4724fef94f4073f9` (prefixo src/main/java/dev/shadowsoffire/apotheosis/). [Ficha host](../✅-apotheosis/mechanics/loot-category-resolution.md) reutilizada; autoridade não transferida. Confirmação fonte do campo privado byType e consumidores não prova sucesso reflexivo no binário.

## Reprodução independente

```sh
git clone https://github.com/Nightwielder23/apothic-category-compat.git
cd apothic-category-compat
git checkout --detach cebf69a37f8c6573fc0c0295e627f4636e7bd026
git ls-tree -r HEAD
git show HEAD:gradle.properties
git ls-tree -r HEAD -- src/main
python3 -c 'import json; v=json.load(open("src/main/resources/data/apotheosis/data_maps/item/loot_category_overrides.json"))["values"]; assert len(v)==13 and set(v.values())=={"apotheosis:bow"}; print(*sorted(v),sep="\n")'
git clone https://github.com/Shadows-of-Fire/Apotheosis.git ../apotheosis-host
git -C ../apotheosis-host checkout --detach e825cd9dcb9a6fff5e163659812ff32390e343a6
git -C ../apotheosis-host grep -n -e byType -e getAvailableAffixes -e 'LootCategory forItem'
```

Comandos acima são receita reproduzível, não alegação de execução local. Nesta sessão consultas GitHub por commit imutável retornaram árvore, blobs e conteúdos e permitiram confrontar as cadeias causais. Para o asset, comparar SHA-256 após download oficial; não alegar igualdade com instalação sem hash local. Gate de índices do repositório deve validar HEAD antes de merge. QA física NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION/fail-closed. Limites de nível 3: config instalada, prioridade efetiva, IDs dos ports, ordenação de lifecycle e reflexão real, regressão de blacklist vazia. Licença MIT, descrições autorais, sem cópia de implementação.

## Continuidade

CATÁLOGO - 1 APOTHIC COMPAT. Novo ciclo N2 após PR #152 fechado/mergeado, sem PR aberto específico encontrado. Branch `catalog/provider/apothic-compat`; checkpoint HEAD e CI no PR canônico. Após aprovação dos gates, reconciliar main e realizar merge único. Não reabrir após conclusão sem gatilho objetivo.
