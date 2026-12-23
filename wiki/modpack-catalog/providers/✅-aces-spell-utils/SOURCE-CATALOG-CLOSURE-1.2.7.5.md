# Ace's Spell Utils — fechamento do catálogo da versão-fonte 1.2.7.5

```text
CATALOG_SOURCE_SCOPE_ONLY
AceTheEldritchKing/Aces_Spell_Utils@df7f5d4ad3caa152b63975b453dcc687782a0d7d
version=1.2.7.5-1.21.1
artifact_sha1=1890b948a0e4456b8d4df6c501170be03130759a
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED
```

## Escopo encerrado

O fechamento cobre o catálogo dos contratos integráveis encontrados na revisão acima: **254 arquivos rastreados, incluindo 143 arquivos Java**, seus registros, exemplos e consumidores. O [manifesto](SOURCE-CATALOG-MANIFEST-1.2.7.5.json) relaciona cada caminho a fichas individuais ou a suporte justificado, fixa o hash de cada arquivo de origem e de cada ficha, e permite detectar fichas novas ou alteradas antes de reutilizar o fechamento. Não é uma enumeração de todos os providers que possam consumir essa biblioteca.

São **122 fichas individuais**: 19 atributos, três escolas, três tipos de dano, 14 tags, oito raridades, seis configurações, um attachment, uma partícula, 27 itens de exemplo, um material de armadura, oito payloads S2C, dois mixins, cinco contratos visuais e 24 contratos de sistemas/helpers. Há **0 standalone spell registrations**. Famílias de API, exemplos, animações e payloads não são somados como magias.

As 118 fichas integradas até a revisão anterior foram preservadas. Esta conclusão acrescenta os quatro novos contratos catalogáveis introduzidos no delta de versão 1.2.7.2 → 1.2.7.5: config `Impact Frame Toggle` (AcesSpellUtilsClientConfig.impactFrameToggle), sistemas `AdvancedTeleportSpell` (nova base abstrata de teleport), `ExtendedAbstractSpell` (nova base abstrata com overrides de animação) e `MerchantTradeUtils` (utilitário de trocas do wandering trader). As demais classes novas são detalhes de implementação de sistemas já catalogados (Mace Casting Family, Emissive Geo Armor Rendering, Active Passive Swords), conteúdo example/devMode-only depreciado, ou renderização/cliente-only.

### Novas fichas incorporadas ao delta

| Grupo | Objeto identificado | Referência ficha |
|---|---|---|
| Config | Impact Frame Toggle | config/impact-frame-toggle.md |
| Systems | Advanced Teleport Spell | systems/advanced-teleport-spell.md |
| Systems | Extended Abstract Spell | systems/extended-abstract-spell.md |
| Systems | Merchant Trade Utils | systems/merchant-trade-utils.md |

### Disposições de suporte

| Grupo do manifesto | Disposição e evidência |
|---|---|
| `AGGREGATE:examples-and-development-content` | A aba `asu_item_tabs` só é registrada fora de produção; os itens e o material são registrados sempre e têm fichas próprias. Modelos, tiers e código demonstrativo são associados aos helpers e exemplos consumidores. Não excluir procs executáveis: dois handlers de livros e um de sheath usam Comet. [Exemplos e rede](NETWORK-MIXINS-AND-EXAMPLES.md), [registros](REGISTRIES-AND-ATTRIBUTES.md), [livros](systems/passive-ability-spellbooks.md), [curios](systems/passive-cooldown-curios.md). |
| `AGGREGATE:provider-contract-metadata` | Wiring de registros, declaração opcional de protocolo `4.0.0`, declaração de mixins, traduções e metadados de namespace não criam novas habilidades. Seus registros e consumidores têm fichas em tags, raridades, config, payloads e mixins. [Mapa de API](API-AND-RUNTIME-SURFACES.md), [proveniência](EVIDENCE-AND-PROVENANCE.md). |
| `AGGREGATE:bootstrap-build-and-publisher-metadata` | Entrypoint, Gradle/wrapper, workflow, README e arquivos de template estabelecem inicialização e proveniência. O manifesto preserva nomes e hashes; a dependência efetiva Iron's é `3.16.2`, não a propriedade obsoleta `3.11.0`. [Proveniência](EVIDENCE-AND-PROVENANCE.md). |
| `AGGREGATE:auxiliary-artwork` | Modelos, texturas e pack artwork, incluindo nomes de affinity-ring, scroll e test-boss, não são registros de entidades, itens ou spells. Os caminhos são retidos individualmente; recursos de VFX/armadura efetivamente usados são associados aos contratos consumidores. Nomes de assets, isoladamente, não comprovam comportamento integrável. |

### Evidência binária delimitada

O JAR do publisher, arquivo `8789930`, corresponde ao SHA-1 registrado acima e possui SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. A comparação encontrou os mesmos nomes de classes externas esperados (143 classes externas v1.2.7.5 vs 132 classes externas v1.2.7.2), com 12 classes novas adicionadas e 1 movida (ExampleSummonSpell movido para examples/). A declaração JSON dos mixins é semanticamente igual. [Identidade e limites](EVIDENCE-AND-PROVENANCE.md).

Isso não certifica corpos de métodos, constantes, ordem de eventos, conjunto completo de recursos ou compilação reproduzível. As fichas descrevem semântica da fonte pinada; riscos como seleção de alvo, cleanup de domínio, uso da mão na loot bag e sincronização de mana não são bugs reproduzidos em jogo.

### Gates que permanecem abertos

| Gate | Estado / próximo requisito |
|---|---|
| Documentação da versão-fonte | Fechada no universo e nos hashes declarados; mudanças invalidam o fechamento até revisão. |
| Certificação estática individual para perks | `118/122`: os 118 certificados da revisão 1.2.7.2 (`a0b2f4c2`) permanecem congelados como prova histórica daquela versão; o delta 1.2.7.2 → 1.2.7.5 alterou 18 arquivos existentes, portanto os 118 não são reafirmados para 1.2.7.5 sem nova auditoria. Os 4 novos contratos de 1.2.7.5 (Impact Frame Toggle, Advanced Teleport Spell, Extended Abstract Spell e Merchant Trade Utils) ainda não têm certificação estática; encerramento do ciclo técnico exige `122/122`. Sem promoção de hooks ou QA física. |
| Hook mutador / integração executável | `NOT_VERIFIED`; requer consumidor real, contrato de autoridade e proteção contra processamento duplicado. |
| Compatibilidade de host | Fonte NeoForge `21.1.230` / Iron's `3.16.2`; BA compile/dev `21.1.248`; ledger físico `21.1.250` / Iron's `3.16.4`. Cadeias estáticas pertinentes foram delimitadas nas fichas; linkage e mixins transformados no ambiente real não foram homologados. |
| QA física do provider | `NOT_TESTED`; servidor/cliente com Ace's e host reais, multiplayer, morte/clone, targeting, reload, VFX e valores de recurso precisam de casos observados. CI do Black Arcana não substitui esses testes. |

O índice alfabético pode registrar este **fechamento documental da versão-fonte** e indicar Acolyte como próxima catalogação. O ledger mantém os 118 contratos estáticos da revisão 1.2.7.2 (`a0b2f4c2`) congelados como prova histórica daquela versão, inclusive Evasive; os 4 novos contratos de 1.2.7.5, incluindo Impact Frame Toggle, ainda aguardam certificação estática. O universo da versão-fonte está fechado e o inventário publisher corrobora a superfície de classes; não afirmar igualdade binária local, hook mutador, QA física, Stage ou alteração de runtime.