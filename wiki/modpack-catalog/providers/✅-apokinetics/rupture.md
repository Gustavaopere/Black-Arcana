# Rupture

**⚠️ Parcial — Machine Gem, 1.0.6; identidade semântica documentada pelo publisher e artefato historicamente identificado.** Gem de melhoria de máquinas com potencial consequência de dano por contato. Não constitui magia autônoma.

## Identidade e proveniência

- Provider / mod ID: Create: Apokinetics / `apokinetics`; Minecraft 1.21.1, NeoForge, Java 21 (ambiente da wiki).
- Artefato: `apokinetics-1.0.6.jar`, CF 1606442/8790422, 1.323.324 bytes; SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`; SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`.
- [Modlist publicada #029](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md) mantém 1.0.6. [Dossiê físico](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Automation%20%2B%20Create%20%2B%20Magic%20%2B%20Technology/%E2%9C%85-create-apokinetics%20v1.0.6.md) registra o SHA-1 físico anterior; [auditoria binária](EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md) e log do job [107897363847](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) confirmam igualdade naquele checkpoint. Não houve releitura física nesta sessão.
- Localizadores de classe abaixo recuperados das linhas `APOKINETICS_REGISTRYISH_CLASS=` desse log, não de corpos de método. Prefixo JVM: `com/fishguy129/apokinetics/`. Nenhuma assinatura, CFG ou relação de chamada é inferida da presença de uma classe.

## Comportamento e condições declarados

O publisher atribui Rupture a melhorias na quebra e no dano por contato de máquinas. A versão 1.0.6 declara corrigir sua contribuição à velocidade de processamento de Crushing Wheels; essa correção não prova multiplicador de dano nem atribuição de autoria. O sistema geral depende de socket aceito, configuração de gem habilitada, pureza e Rotation. [Descrição](https://www.curseforge.com/minecraft/mc-mods/apokinetics) · [Release 1.0.6](https://www.curseforge.com/minecraft/mc-mods/apokinetics/files/8790422) · [Ledger de gemas](MACHINE-GEMS-1.0.6.md).

## Localizadores e limites

No log SHA-exato aparecem `content/MachineGem`, `compat/apotheosis/MachineGemBonus`, `content/socket/MachineCompatibility`, `content/socket/MachineSocketContainer`, `content/socket/MachineSocketData` e `content/rotation/GemRotation`. São classes gerais candidatas a investigar requisitos e magnitude; **o vínculo específico de Rupture com essas classes e os consumidores de Crushing Wheel ainda não foi demonstrado**. O log registra 13 recursos de gemas, sem enumerar suas identidades. Não inferir o ID de Rupture a partir do nome de apresentação nem tratar 13 recursos como 13 tipos.

Registry ID, máquinas elegíveis, callbacks de quebra/dano, filtros de entidade, dano base e tipo, multiplicadores, unidade de velocidade, raio, AOE, cooldown/frequência, custos/consumo, autoria, persistência e consequências de quebra: **NÃO VERIFICADO**. Não há comprovação de projétil ou mana de cast. Distinguir aumento de velocidade de processamento de dano a entidades e efeitos sobre blocos; não equiparar os três sem prova dos consumidores.

## Interoperabilidade

Uma perk que altere dano de máquinas, quebra ou processamento necessita comprovar o produtor do bônus de Rupture, sua leitura por máquina e a chamada final ao motor Create/Minecraft. Não atribuir automaticamente o dano ao jogador que instalou a gema. O provider é responsável pelos efeitos de socket; Create é responsável pelas máquinas. Sem boundary comprovado, manter fail-closed.

## Reprodução, limites e pendências

Consultar o [log original](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) (passo Temporary Apokinetics 1.0.6 exact binary semantic audit NON-MERGE), comparando as linhas de hashes e os caminhos acima. Para fechar nível 2, obter o mesmo artefato pela coordenada `curse.maven:apokinetics-1606442:8790422`, conferir SHA-1 e SHA-256 e inspecionar somente as classes produtoras/consumidoras pertinentes com Java 21 (`javap -p -s -c`), seguindo chamadas até o efeito material. O JAR não foi acessível ao terminal nesta sessão; a auditoria anterior comprova identidade e presença, não o comportamento causal. Nenhum hook mutador homologado ou QA físico executado: `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não inserir certificado estático até resolver os eixos materiais.
