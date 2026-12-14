# Ars Creo 5.4.0 — fechamento do Nível 2 em 14/12/2026

**7/7 contratos técnicos estáticos** · `████████████████████ 100%` · [índice local](INDEX.md) · [progresso global](../INDEX.md)

O universo fechado é o comportamento fornecido por `ars_creo` 5.4.0 para Minecraft 1.21.1. Cada ficha descreve uma família com seus gatilhos e variantes. A [PR #1278](https://github.com/Gustavaopere/Black-Arcana/pull/1278) já certificava as sete. Faltavam a reconciliação do conjunto de registros e dos consumidores na versão atual do Ars Nouveau, além da correção de referências de bytecode. O denominador individual permanece sete. Não há glyph, feitiço, efeito de status, encantamento ou ritual registrado pelo próprio Creo.

## Identidade e limite da evidência

A [modlist do RPG](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1007-L1143) na revisão `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`, blob `5886f09c5e89dc556f402de26edd017e20c705be`, identifica o loader e os três componentes. O [manifesto](EXACT-5.4.0-N2-EVIDENCE.json) fixa URLs de distribuição, nomes, tamanhos, SHA-1 e SHA-256 dos quatro JARs e SHA-256 das entradas examinadas.

| Ordem | Artefato | Evidência de versão |
|---|---|---|
| 042 | [ars_creo-1.21.1-5.4.0.jar](https://cdn.modrinth.com/data/fZ324GMc/versions/LqOllHms/ars_creo-1.21.1-5.4.0.jar) | 95 973 bytes. SHA-1 `22a6afd4fbe76354acc9c1ba076c89a94d120d94`, SHA-256 `50f0fe5c5f855151c1482c1772ea94c2eaadc2b0c85c963bb9aeb421fc801e4f`. Coincidem com a [prova física anterior](EXACT-BINARY-SYSTEMS-5.4.0.md). |
| 047 | Ars Nouveau 5.14.0 | Instalação declarada. Publicação CurseForge `9924713` com SHA-1 `34172009aa3bdef9449e863c4223fdbe947a891d`. Sem hash físico nessa declaração, a verificação dos consumidores vale para o binário publicado dessa versão. |
| 116 | Create 6.0.10 | SHA-1 `0e97e49837bed766e6f28a4c95b04885d6acc353` conforme o dossiê físico. |
| 001 | NeoForge 21.1.250 | Distribuição Maven `universal`. As classes de fluido relevantes estão identificadas no manifesto. |

O [dossiê de Creo](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/Magic%20%2B%20Technology/%E2%9C%85-ars-creo%20v5.4.0.md) identifica corretamente o arquivo. Sua menção a oito blocos e oito tipos de entidade de bloco diverge dos registros e dos dados abaixo. Para reproduzir a reconciliação, os blobs dos dossiês de Creo, Nouveau e Create nessa árvore são respectivamente `0d7918425dcf63049f8ce9e77dd6b8f2bf5282a8`, `23d0f3791c2b5bbe5e91f6d9bfaa2e3ac1c39215` e `4c04561e6568e165ef926d0026ee61e66db19c20`.

A [fonte de 5.4.0](https://github.com/baileyholl/Ars-Creo/tree/6a99d36fab441653478fc49de8f28164f0894eb2) está fixada em `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`. Os parâmetros de desenvolvimento `ars_version=5.5.0.974` e `neo_version=21.1.206` e o host 5.13.1 do levantamento de outubro são históricos. A leitura segue os artefatos acima antes de transformações no jogo. A [divergência da licença](../../meta/PROVENANCE-DELTA-PHASE2S-ARS-CREO.md) continua registrada. Nenhum binário, fonte do mod ou asset foi incorporado.

## Do ponto de entrada às sete fichas

`ArsCreo.<init>` instala os listeners. `registers` e `registerEvents` conectam [registros](REGISTRIES.md) e itens. `commonSetup` registra a informação cinética do item, chama `CreateCompat.setup` @29 e `setupDisplayBehaviors` @32 e associa as duas variantes de `SourceInfo`. Os offsets abaixo são de `CreateCompat.setup` salvo indicação em contrário.

| Ficha e variantes | Registro e limite para perks |
|---|---|
| [Source em estruturas móveis](systems/contraption-source-provider.md) | @115/139 para jarra comum e criativa. `SourceInfo` resolve por bloco. `SourceJarBehavior` controla a associação ao nível. O mixin e o contrato de simulação de `ISourceTile` afetam a consulta, a retirada e a tentativa de restituição. |
| [Display Sources](systems/display-sources.md) | `setupDisplayBehaviors` conecta `ars_creo:turret` e `ars_creo:source_jar` por bloco e por tipo de entidade. As duas leituras alimentam o mesmo sistema de apresentação. |
| [Portais](systems/moving-portals.md) | @185/209, movimento e colisão. `PortalTile` resolve a viagem. Feedback, distância de queda e deslocamento são observações distintas. |
| [Rituais](systems/moving-rituals.md) | @233/257, movimento e interação. A instância vem do registro externo. Itens, Source, retomada e conclusão pertencem à mesma execução do braseiro. |
| [Torres móveis](systems/moving-spell-turrets.md) | @19/43, interação e ator da básica. @67/91, temporizada e encantada. Resolução por toque ou projétil após tentativa de pagamento. A giratória aparece apenas no sistema de exibição. |
| [Jarra de poções](systems/potion-jar-fluid-bridge.md) | `ArsCreo.registerCapability` @1–18 expõe `PotionTank`. A diferença entre mB e unidades da jarra e as duas sobrecargas de drenagem afetam a automação. |
| [Starbuncle Wheel](systems/starbuncle-wheel.md) | @161, coeficiente de capacidade. `ars_creo:starbuncle_wheel` é o único bloco com item e tipo de entidade de bloco próprios. Os três registros identificam a mesma máquina. |

## Conferência de cobertura

O JAR tem **65 arquivos**. O manifesto enumera todos os caminhos, inclusive classes internas. O agrupamento abaixo atribui cada uma das **47 classes** a um único grupo para conferência. Classes de suporte compartilhadas podem ser consumidas por mais de uma ficha.

| Grupo | Quantidade | Classes pelo nome simples |
|---|---:|---|
| Source | 8 | `SourceInfo`, `SourceUtilMixin`, `SourceJarBehavior`, `ContraptionUtils`, `ContraptionSource`, `ContraptionSourceProvider`, `SourceJarInfo`, `CreativeSourceJarInfo` |
| Displays | 2 | `TurretDisplaySource`, `SourceJarDisplaySource` |
| Portais | 3 | `PortalBehavior`, `PortalBehavior$PortalData`, `PortalMovingInteraction` |
| Rituais | 3 | `RitualBehavior`, `RitualBehavior$RitualData`, `RitualInteraction` |
| Torres | 6 | `ITurretBehavior`, `AbstractTurretBehavior`, `BasicTurretBehavior`, `TimerTurretBehavior`, `EnhancedTurretBehavior`, `ContraptionCaster` |
| Poções | 1 | `PotionTank` |
| Roda | 7 | `StarbuncleWheelBlock`, `StarbuncleWheelTile`, `StarbuncleWheelRenderer`, `StarbuncleWheelModel`, `CreoConfig`, `LibBlock`, `ModBlockRegistry` |
| Entrada, regras e documentação | 7 | `ArsCreo`, `CreateCompat`, `CreateCompat$1`, `ArsNouveauRegistry`, `CreativeTabRegistry`, `ModEntities`, `GeoEntityRendererMixin` |
| Cliente e aparência | 6 | `ClientHandler`, `ClientHandler$1`, `ClientHandler$1$1`, `TrainHatMap`, `TrainHatMap$TrainData`, `GeoTrainHatRenderer` |
| Transporte ao cliente | 4 | `ACNetworking`, `ACNetworking$ClientMessageHandler`, `PacketUpdateContraption`, `PacketUpdateJarContraption` |

- A aba `ars_creo:general`, as entradas de guia para a roda, displays e fluidos e a apresentação de chapéus não introduzem outra ação de jogo. `ModEntities` não registra entidades. `ars_creo.mixins.json` relaciona os dois mixins da tabela. `GeoEntityRendererMixin` participa da apresentação cliente.
- `ACNetworking.register` usa protocolo `2` e `playToClient` para `ars_creo:update_jar` e `ars_creo:update_contraption`. Os receptores localizam a estrutura por ID e atualizam a representação do bloco por posição local. O primeiro recompõe o nível visual da jarra, o segundo aplica estado e dados de bloco. [Registro e limites de envio](TECHNICAL-AUDIT.md). Esses pacotes não confirmam uma ação do servidor.
- Dos cinco JSON em `data/`, quatro pertencem à roda. A [receita sem forma](ACQUISITION-RECIPES.md) usa um amuleto e uma roda d’água, a tabela de saque tem uma rolagem com `survives_explosion` e duas tags acrescentam a roda a `mineable/axe` e `mineable/pickaxe`. O quinto inclui `ars_nouveau:portal` em `create:brittle`. O teste de movimento @269 abrange portal e braseiro. A classificação por tag e a permissão de movimento são consultas distintas.
- Completam o arquivo nove recursos visuais ou de tradução e quatro arquivos de metadados, incluindo o descritor de mixins. Os efeitos individuais de uma composição ou de um ritual permanecem com seu registro de origem. Novos datapacks, suplementos ou código de terceiros que estendam `SourceInfo` não integram este universo.

## Reprodução independente

Com Python 3 e JDK 21, salve os quatro artefatos das URLs do manifesto em uma pasta temporária usando os nomes `artifact`. Na pasta deste documento defina `JARS` como o caminho dessa pasta e execute o trecho abaixo. Ele verifica a identidade inteira, rejeita entradas duplicadas ou omitidas no Creo e desassembla as classes selecionadas para inspeção, sem iniciar o jogo.

```python
from hashlib import sha1, sha256
from pathlib import Path
from zipfile import ZipFile
import json, os, subprocess

root = Path(os.environ["JARS"])
manifest = json.loads(Path("EXACT-5.4.0-N2-EVIDENCE.json").read_text())
for key, item in manifest.items():
    jar = root / item["artifact"]
    data = jar.read_bytes()
    assert len(data) == item["size_bytes"]
    assert sha1(data).hexdigest() == item["sha1"]
    assert sha256(data).hexdigest() == item["sha256"]
    files = item["entries_sha256"]
    with ZipFile(jar) as archive:
        names = [f.filename for f in archive.infolist() if not f.is_dir()]
        if key == "creo":
            assert sorted(names) == sorted(files) and len(names) == 65
        for path, digest in files.items():
            assert sha256(archive.read(path)).hexdigest() == digest, path
    classes = [x[:-6].replace("/", ".") for x in files if x.endswith(".class")]
    with (root / (key + ".txt")).open("w") as out:
        subprocess.run(["javap", "-classpath", str(jar), "-p", "-c", "-s",
                        "-l", "-v", *classes], check=True, stdout=out)
```

Compare os descritores, chamadas e saltos nos métodos indicados pelas fichas. Para a simulação de Source, confira também `LocalVariableTable` e as anotações de injeção. A verificação de hashes sozinha não demonstra causalidade.

## Autoridade e aceitação

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

As [regras de integração](INTEGRATION-RULES.md) se aplicam às sete fichas. O Black Arcana continua responsável por seu próprio casting e pelas políticas de mundo. O RPG Skill Tree só pode considerar progressão mediante autoria verificável e resultado confirmado pelo servidor. Para o Enshrouded, a fronteira documentada é de compatibilidade externa, sem presumir contrato de escrita, propriedade de recursos ou sincronização de progresso. Faltando uma dessas garantias, a integração permanece inativa. Os casos de aceitação nas fichas são testes futuros de execução.
