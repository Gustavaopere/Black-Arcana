# Leafcutter Ant Pupa

**Estado:** ⚠️ PARTIAL — fundação de colônia por interação de item, consumidor de hive a fechar.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1. Registro `alexsmobs:leafcutter_ant_pupa`, AMItemRegistry.<clinit> @1744–1755, LEAFCUTTER_ANT_PUPA. ItemLeafcutterPupa class SHA-256 c9cfa9fc81504a4519042a632baf871b06e1630d05db49030453074215b19efd. JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, publisher SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8, 27452738 bytes. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc #21; não prova nova inspeção física.

## Ativação, efeitos, condições, targeting e custos

`ItemLeafcutterPupa.useOn(UseOnContext)InteractionResult` Code 991188df0f0e3c58775bcefa455e8af58e3c16304825fe6318f12604b7341d52, javap @0–258: clickedPos e bloco abaixo devem pertencer a AMTagRegistry.LEAFCUTTER_PUPA_USABLE_ON; falha retorna PASS sem execução do ramo. Player não nulo emite BLOCK_PLACE; toca AXE_STRIP volume/pitch1. Só no servidor solicita setBlock(clickedPos, LEAFCUTTER_ANTHILL.defaultBlockState,11) e setBlock(below, LEAFCUTTER_ANT_CHAMBER.defaultBlockState,11), ambos retornos ignorados. Se getBlockEntity(clickedPos) instanceof TileEntityLeafcutterAnthill, n=min(3,AMConfig.leafcutterAntColonySize), itera i=0..n−1: new EntityLeafcutterAnt(LEAFCUTTER_ANT,level), setQueen(i==0), tryEnterHive(ant,false,100). Não há addFreshEntity nesse corpo; não declarar que ants são instanciadas no mundo/aceitas pelo hive. Player não nulo e !creative → shrink(1), inclusive se tile não existir ou setBlock falhar após gate de tags; player nulo/creative não debita. Retorna AMCompat.sidedSuccess(level.isClientSide). Nenhum mana, cooldown, área além dos dois blocos ou dano próprio.

## Estado e boundary

A colônia pertence ao hive do provider; não atribuir ants a player/caster. A lista de ocupantes, sucesso/limites do tryEnterHive, ownership, serialização e release de ants, valor default e faixa de leafcutterAntColonySize, tag stock e binding da factory precisam de prova causal complementar. Não duplicar a criação do hive/entidades ou o débito; world safety fail-closed. Não contar os dois blocos ou ants componentes como novos casts. Esta raiz altera dois blocos e inicializa colônia, distinta de simples bucket/egg de vanilla. `NO_MUTATION`, hook NOT_VERIFIED, QA NOT_TESTED.

## Validação

Artefato histórico 11202548934, ZIP SHA-256 e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d, javap-all-item-bytecode.txt SHA-256 16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07, hashes.txt registra publisher SHA exato; confrontado com registry_census do artifact 16124658983, JSON SHA-256 2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4. Reproduzir javap -p -c -s com JAR SHA-exato para ItemLeafcutterPupa, AMItemRegistry e TileEntityLeafcutterAnthill.tryEnterHive, config/tags; concluir apenas quando liquidação nativa do hive comprovada.

## Complemento causal — 08/12/2026

Tag publisher data/alexsmobs/tags/block/leafcutter_pupa_usable_on.json SHA-256 249a3ee633a902bbcc5d32e92cc06a4368cb1a58974a34bcb3b073d4654a76a3: replace=false, referência #alexsmobs:am_spawns. Conteúdo do recurso oficial com correspondência hash individual (blob 51ba604a8370fb2116784af19226170f10e2881f). Falta expansão stock am_spawns e tryEnterHive/Ant/serialização; não inferir sucesso de armazenamento das entidades.

**Proveniência:** CI [47973045177](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47973045177) SUCCESS, artifact 16128994328, publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, ZIP `db2c2e2e7c7aa8aa1c44e42e503477dfe525c5a0e095be374e4771cd62a1ed7e`, interoperability-followup.json `05e84d3767c660ad809e7284fc25de4f91f83ce4561028a42e1ceb67f8538378`, hashes recalculados. Grupos candidate_gameplay_followup, candidate_gameplay_roots e residual_contracts; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output`. Estado PARTIAL preservado, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.
