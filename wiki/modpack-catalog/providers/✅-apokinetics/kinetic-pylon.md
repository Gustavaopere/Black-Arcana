# Kinetic Pylon

**⚠️ Parcial — 1.0.6, identidade do artefato e localizadores binários históricos; contrato causal não certificado.** Sistema de área com relevância direta para atributos de gemas de jogadores; não é uma magia ou três casts distintos.

## Identidade e proveniência

- Provider / mod ID: Create: Apokinetics / `apokinetics`; Minecraft 1.21.1, NeoForge, Java 21 (ambiente da wiki).
- Artefato: `apokinetics-1.0.6.jar`, CF 1606442/8790422, 1.323.324 bytes; SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`; SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`.
- [Modlist publicada #029](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md) mantém 1.0.6. [Dossiê físico](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Automation%20%2B%20Create%20%2B%20Magic%20%2B%20Technology/%E2%9C%85-create-apokinetics%20v1.0.6.md) registra o SHA-1 físico anterior; [auditoria binária](EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md) e log do job [107897363847](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) confirmam igualdade naquele checkpoint. Não houve releitura física nesta sessão.
- Localizadores de classe abaixo recuperados das linhas `APOKINETICS_REGISTRYISH_CLASS=` desse log, não de corpos de método. Prefixo JVM: `com/fishguy129/apokinetics/`. Nenhuma assinatura, CFG ou relação de chamada é inferida da presença de uma classe.

## Comportamento descrito pelo publisher

O Pylon usa estatísticas de encantamento próximas: Eterna reduz stress de rede, Arcana aumenta capacidade de stress gerada e Quanta concede bônus temporário às estatísticas de gemas de jogadores próximos. A descrição afirma seleção do Pylon de maior potência em áreas sobrepostas. Configuração expõe raio, intervalo de revarredura, tetos por estatística e fontes adicionais por bloco/tag. Isso é descrição funcional, não prova de fórmula ou regra exata de desempate. [Publisher](https://www.curseforge.com/minecraft/mc-mods/apokinetics) · [Ledger agregado](MACHINE-GEMS-1.0.6.md).

## Localizadores binários recuperados

| Caminho relativo ao prefixo JVM (sem extensão .class) | Questão causal a comprovar |
|---|---|
| `content/pylon/KineticPylonBlock`, `KineticPylonBlockEntity`, `KineticPylonBlockItem` | Registro, ativação, varredura e lifecycle do bloco |
| `content/pylon/KineticPylonBlockEntity$ConfiguredSources`, `$SourceMatcher`, `$ScanProgress`, `$ScanResult` | Fontes aceitas, geometria, cadência e filtros |
| `content/pylon/KineticPylonManager`, `KineticPylonManager$Selection`, `$NetworkSources`, `$Energy` | Seleção entre pylons, agregação, limites |
| `content/pylon/KineticPylonPlayerEvents`, `KineticPylonPlayerEvents$PlayerQuantaState`, `KineticPylonGemHooks`, `KineticPylonCuriosCompat`, `compat/apotheosis/ApotheosisGemCompat` | Aplicação/remoção do bônus do jogador, gemas e equipamentos elegíveis |
| `content/pylon/KineticPylonStressMath`, `KineticPylonEffect`, `KineticPylonNetworkData`, `KineticPylonNetworkState`, `KineticPylonWorldEvents` | Consumidores cinéticos, persistência e atualização do mundo |

As classes são localizadores candidatos; a tabela não estabelece ordem de chamadas nem authority de métodos individuais.

## Parâmetros e integração

Registry ID, trigger/tick server-side, raio/unidade, geometria e filtros de jogadores, duração, regras de saída da área, custos/energia, escalonamento e caps numéricos: **NÃO VERIFICADO**. Dano direto, projéteis e mana de cast não são descritos pelo publisher; não presumir ausência no bytecode. Owner, persistência, deduplicação de bônus, aplicação em Curios e interação com Rotation exigem os consumidores reais.

Perks de alcance, duração, potência ou atributos de gemas poderiam interagir conceitualmente com Quanta. Investigar primeiro seleção e liquidação de modificadores, inclusive remoção ao sair da área. Create conserva autoridade cinética; Apokinetics possui o sistema de Pylon; a composição efetiva de atributos depende do host Apotheosis/Apothic. Nenhuma API/evento público ou ponto mutador foi comprovado.

## Reprodução, limites e pendências

Consultar o [log original](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) (passo Temporary Apokinetics 1.0.6 exact binary semantic audit NON-MERGE), comparando as linhas de hashes e os caminhos acima. Para fechar nível 2, obter o mesmo artefato pela coordenada `curse.maven:apokinetics-1606442:8790422`, conferir SHA-1 e SHA-256 e inspecionar somente as classes produtoras/consumidoras pertinentes com Java 21 (`javap -p -s -c`), seguindo chamadas até o efeito material. O JAR não foi acessível ao terminal nesta sessão; a auditoria anterior comprova identidade e presença, não o comportamento causal. Nenhum hook mutador homologado ou QA físico executado: `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não inserir certificado estático até resolver os eixos materiais.
