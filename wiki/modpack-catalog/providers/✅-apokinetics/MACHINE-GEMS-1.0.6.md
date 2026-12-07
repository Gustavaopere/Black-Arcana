# Create: Apokinetics 1.0.6 — Machine Gem capability ledger

Status: `PUBLISHER-DOCUMENTED SUPPORT CAPABILITIES / 12 TYPES / NOT SPELL IDENTITIES`

## Evidence boundary

Current physical identity:

- `apokinetics-1.0.6.jar`;
- mod id `apokinetics`;
- runtime `1.0.6`;
- physical SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`;
- sibling physical order #29.

Publisher release:

- CurseForge project/file `1606442 / 8790422`;
- exact release filename `apokinetics-1.0.6.jar`;
- publisher description exposes twelve Machine Gem types.

This ledger records the public capability contract. It does not copy implementation internals and does not infer exact numeric values from defaults.

## Capability table

| Machine Gem | Publisher-documented capability | Catalog role | Strict spell-semantic count |
|---|---|---|---:|
| Velocity | speeds processing | industrial throughput augmentation | 0 |
| Equilibrium | lowers stress use | kinetic efficiency augmentation | 0 |
| Precision | can preserve inputs | resource-efficiency / anti-dupe-sensitive augmentation | 0 |
| Yielding | adds outputs | production-yield augmentation | 0 |
| Impact | increases mechanical force | force/impact augmentation | 0 |
| Extension | adds reach/range | machine spatial augmentation | 0 |
| Ignition | improves heat/fuel efficiency | thermal/fuel augmentation | 0 |
| Frostwork | unlocks cold-fan recipes | processing-mode augmentation | 0 |
| Flowing | improves fluid machinery | fluid-process augmentation | 0 |
| Conveyance | speeds logistics | transport/logistics augmentation | 0 |
| Momentum | unlocks high-speed belt recipes and boosts kinetic sources | high-speed/kinetic augmentation | 0 |
| Rupture | improves breaking/contact damage | machine damage/breaking augmentation | 0 |

Total publisher-documented Machine Gem capability types: **12**.

Strict spells/glyphs/rituals contributed by this table: **0**.

## Purity and Rotation

Publisher documentation states that gem purity establishes starting strength and that Rotation can further grow bonuses through the RPM-powered Apokinetic Table.

The physical dossier records these purity labels:

- Cracked;
- Chipped;
- Flawed;
- Normal;
- Flawless;
- Perfect.

Numeric values remain config-authoritative and are not copied into this catalog without the deployed config.

## Kinetic Pylon

The publisher documents conversion of nearby Apothic Enchanting stats into factory effects:

- **Eterna** → lower network stress use;
- **Arcana** → greater generated stress capacity;
- **Quanta** → temporary nearby player-gem stat boost.

The strongest overlapping Pylon applies according to the publisher description.

These are provider systems, not independent spell identities.

## Factory tools

- **Factory Locator** — traces moving items.
- **Factory Scanner** — groups nearby kinetic networks and reports RPM, stress, machine state and likely problems.
- **Apokinetic Wrench** — socket/tool interaction and, in 1.0.6, normal Create Wrench compatibility.
- **Apokinetic Table** — Rotation progression for gems.

These are not counted as spells.

## Configuration gates

Publisher configuration surfaces include:

- socket system enable/disable;
- default/per-machine/maximum socket counts;
- machine blacklists;
- accepted gem sets;
- per-gem enable/disable;
- per-purity gem values;
- Yielding bonus-output policy;
- Frostwork and Momentum processing toggles;
- cold-source and RPM thresholds;
- Locator/Scanner ranges and scan caps;
- Kinetic Pylon limits;
- Rotation/Table parameters;
- Jade/JEI integrations.

Therefore the exact deployed effective capability set remains conditioned by the pack config.

## Deduplication consequences

Future Black Arcana design should not treat the following as unexplored magical gaps without first accounting for Apokinetics:

- machine speed enhancement;
- machine stress reduction;
- input preservation;
- output multiplication;
- machine range extension;
- thermal/fuel efficiency;
- cold-process enablement;
- fluid-machine enhancement;
- logistics acceleration;
- kinetic high-speed processing;
- machine breaking/contact damage.

This does not prohibit Black Arcana spells with superficially similar outcomes; it requires a real semantic distinction in authority, target, cost and gameplay role.

## Individualização parcial — 02/12/2026

O inventário anterior de 12 tipos de Machine Gem não é alterado. Três superfícies previamente descritas foram individualizadas por relevância direta a atributos, progressão ou dano: [Kinetic Pylon](kinetic-pylon.md), [Rotation](rotation.md) e [Rupture](rupture.md). Os localizadores vêm do log binário histórico da versão 1.0.6, sem nova inspeção de corpos de método. O recorte de fichas observadas passa de 0 para 3; **0/3 certificados**, universo integral não fechado, nenhuma nova identidade de magia. Os outros 11 tipos de Machine Gem permanecem no inventário agregado enquanto a relevância funcional e os consumidores forem triados. A auditoria observou 13 recursos de gemas; ainda não há correspondência demonstrada entre recursos e 12 tipos, portanto o universo não deve ser aumentado por inferência. `NO_MUTATION`.

## Auditoria SHA-exata — 05/12/2026

A [nova evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md) confirma 12 JSONs regulares de gemas e 12 membros do enum, com valores declarativos e defaults de código distintos. As três fichas existentes foram aprofundadas a partir do bytecode verificado. O registro histórico acima permanece como checkpoint anterior; não representa o estado da evidência atual. Os valores efetivos dependem da configuração e da combinação de gemas. Nenhum certificado foi promovido sem demonstração do consumidor.

### Individualização dos objetos — mesmo PR canônico

As 12 gemas têm agora fichas próprias, além de Kinetic Pylon e Rotation. São **14 fichas observadas, 0 certificadas**; não 14 magias. O inventário de objetos relevantes ainda não está fechado. Os novos contratos incluem fórmulas e guards estáticos dos helpers de máquina, com lacunas explícitas nos consumidores. [Índice](INDEX.md) · [prova SHA-exata](EXACT-1.0.6-CAUSAL-EVIDENCE.md). A segunda passagem de bindings e consumidores está registrada no [run 47588713599](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599), sem conclusão presumida.

### Segunda passagem confirmada

O job 145889777709 concluiu SUCCESS e confirmou registros, corpos de consumidores e annotations. Consulte [evidência compartilhada](EXACT-1.0.6-CAUSAL-EVIDENCE.md#segunda-passagem-de-bindings-e-consumidores--05122026). A persistência das gemas é attachment de block entity, com lista de ItemStacks, prefixo de slots ativos e atualização/sincronização no produtor MachineSocketContainer; não é uma lista de buffs do jogador. O recorte de 14 fichas permanece sem promoção automática. A triagem de ferramentas e do subsistema de sockets continua necessária.

### Fechamento estático individual

Conveyance e Equilibrium têm settlement e consumidores confirmados e certificados estáticos individuais registrados (2/14 observadas). Nenhuma afirmação de fechamento integral, hook mutador ou QA física.

### Terceira passagem — 06/12/2026

Ignition e Impact: contratos estáticos individuais certificados após revisão dos consumidores, fórmulas, persistência e contexto. Frostwork: settlement multi/solo e integração Precision/Yielding aprofundados, ainda parcial. 4/14 fichas observadas certificadas. Universo integral aberto; nenhuma alteração de runtime/hook/QA.

### Quarta passagem — 06/12/2026

Kinetic Pylon e Velocity: consumidores, atribuição, limites e persistência fechados no escopo técnico estático. Rupture, Precision, Rotation e Yielding aprofundados, não promovidos. 6/14 fichas observadas certificadas; universo integral ainda aberto. Jobs SHA-exatos 145887135337/145889777709 reutilizados. Novo job 146198363326 para lacunas de host/receitas/triagem ainda sem resultado.

### Quinta passagem — 06/12/2026

Job 146198363326 SUCCESS; recursos, codec, consumidor Create e registro de evento reconciliados. Frostwork, Momentum e Rupture certificados no nível 2 estático individual. **9/14 fichas observadas**, universo integral ainda aberto; Extension, Flowing, Precision, Rotation e Yielding permanecem parciais. Triagem de sockets e Factory Locator ainda necessária. Nenhum hook mutador ou QA promovido.

### Sexta passagem e revisão de universo — 06/12/2026

Extension já certificado (10/14 na revisão anterior). Evidência nativa de componentes, cooldowns e settlement justifica incluir [Factory Locator](factory-locator.md), [Factory Scanner](factory-scanner.md) e [Machine Sockets](machine-sockets.md). Recorte 14→17, **10/17 certificados**, sem alterar o total de 12 Machine Gems ou criar spell IDs. Wrench e Table são produtores; shard insumo. As novas fichas são parciais, com lacunas explícitas; ainda não fechar universo nem promover hooks/QA. Mesmo PR #1360.

### Fechamento estático — 06/12/2026

17/17 contratos individuais completos para o universo SHA-exato identificado; 12 gemas e 5 sistemas/ferramentas, zero spell IDs. Checkpoints anteriores permanecem históricos. [Prova de fechamento](EXACT-1.0.6-CAUSAL-EVIDENCE.md#fechamento-de-flowing-machine-sockets-e-universo-técnico--06122026), [índice](INDEX.md). Defaults e fórmulas estáticas registrados; config implantada não observada, NO_MUTATION, hook não verificado, QA física não executada.
