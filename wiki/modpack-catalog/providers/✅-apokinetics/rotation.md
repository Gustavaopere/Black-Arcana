# Rotation

**⚠️ Parcial — sistema de progressão de gemas, 1.0.6; sem certificação estática.** Relevante a Mastery e composição de atributos; não contar como cast nem duplicar como objeto separado para cada callback do Table ou Gem Case.

## Identidade e proveniência

- Provider / mod ID: Create: Apokinetics / `apokinetics`; Minecraft 1.21.1, NeoForge, Java 21 (ambiente da wiki).
- Artefato: `apokinetics-1.0.6.jar`, CF 1606442/8790422, 1.323.324 bytes; SHA-1 `8af4fc7fb17f4d60ead9d0c098d0650d6fdefa68`; SHA-256 `ca4f24cec8f5c9b5126989967498bb4857225a062f183e54000f17a4ca2a74fb`.
- [Modlist publicada #029](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md) mantém 1.0.6. [Dossiê físico](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/Addons%20%2B%20Automation%20%2B%20Create%20%2B%20Magic%20%2B%20Technology/%E2%9C%85-create-apokinetics%20v1.0.6.md) registra o SHA-1 físico anterior; [auditoria binária](EXACT-1.0.6-BINARY-SEMANTIC-AUDIT.md) e log do job [107897363847](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) confirmam igualdade naquele checkpoint. Não houve releitura física nesta sessão.
- Localizadores de classe abaixo recuperados das linhas `APOKINETICS_REGISTRYISH_CLASS=` desse log, não de corpos de método. Prefixo JVM: `com/fishguy129/apokinetics/`. Nenhuma assinatura, CFG ou relação de chamada é inferida da presença de uma classe.

## Comportamento declarado

A progressão Rotation aumenta bônus de gemas trabalhadas no Apokinetic Table energizado pela rede cinética. O publisher descreve opções para habilitar Rotation em Machine Gems e gemas comuns de Apotheosis, bônus por nível, requisitos de nível, stress base e sua progressão/limite. A release 1.0.6 declara correções na atualização de gemas já no máximo, preservação de Rotation nos Gem Cases, priorização de extração da maior Rotation e separação de stacks com valores de Rotation diferentes. Esses pontos são afirmações do publisher, não execução observada. [Release 1.0.6](https://www.curseforge.com/minecraft/mc-mods/apokinetics/files/8790422) · [Descrição do sistema](https://www.curseforge.com/minecraft/mc-mods/apokinetics).

## Localizadores binários recuperados

| Caminho relativo ao prefixo JVM (sem extensão .class) | Lacuna técnica |
|---|---|
| `content/rotation/GemRotation`, `GemRotation$ThresholdCache` | Estado, limiares, fórmula, clamp e arredondamento |
| `content/rotation/GemBonusIds`, `compat/apotheosis/ApotheosisGemCompat`, `compat/apotheosis/MachineGemBonus` | Identidade de bônus e consumidor de estatísticas |
| `content/rotation/GemCaseRotationAccess` | Identidade e settlement de stacks no armazenamento e extração |
| `content/item/ApokineticTableItem`, `ApokineticTableItem$LevelRow` | Localizador do item/interface de progressão; não prova o produtor do tick de carregamento |

Registry/component IDs, implementação do bloco/BlockEntity produtor, métodos e assinaturas, custo em RPM/stress, cadência, estado em NBT/components, limites, persistência após reload, regras de composição e autorização do jogador: **NÃO VERIFICADO**. Não confundir nome de classe com API pública. Dano, alcance, targeting de combate, projéteis e mana: não descritos como características autônomas deste sistema.

## Interoperabilidade

Perks de progressão de gemas ou de magnitude de atributos exigem separar ganho persistido de Rotation do bônus efetivo e da contribuição do Pylon. A autoridade de Rotation é Apokinetics, da rede cinética Create e das gemas do host Apotheosis/Apothic. A ausência de prova do componente e dos consumidores impede qualquer recomendação de alteração mutadora; não duplicar a progressão em Mastery.

## Reprodução, limites e pendências

Consultar o [log original](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36079263855/job/107897363847) (passo Temporary Apokinetics 1.0.6 exact binary semantic audit NON-MERGE), comparando as linhas de hashes e os caminhos acima. Para fechar nível 2, obter o mesmo artefato pela coordenada `curse.maven:apokinetics-1606442:8790422`, conferir SHA-1 e SHA-256 e inspecionar somente as classes produtoras/consumidoras pertinentes com Java 21 (`javap -p -s -c`), seguindo chamadas até o efeito material. O JAR não foi acessível ao terminal nesta sessão; a auditoria anterior comprova identidade e presença, não o comportamento causal. Nenhum hook mutador homologado ou QA físico executado: `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não inserir certificado estático até resolver os eixos materiais.
