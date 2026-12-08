# Gem Smashing

**✅ Contrato técnico estático — conversão de gemas soltas em pó por bigorna.**

## Identidade

Apotheosis 8.9.0, Minecraft 1.21.1, NeoForge, Java 21; release oficial `7dd7cec26830074f1745529eb8f1f533092733d0`; JAR previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada continua 8.8.0. Escopo da fonte pinada, sem presumir instalação ou paridade binária nova. `AdventureEvents.gemSmashing(AnvilLandEvent):void`, listener NeoForge; input `apotheosis:gem`, output `apotheosis:gem_dust`.

## Ativação, targeting, parâmetros e efeito

Placebo 9.9.4 injeta TAIL de AnvilBlock.onLand(Level,BlockPos,BlockState,BlockState,FallingBlockEntity):void e posta AnvilLandEvent. Host 1.21.1 consultado em espelho Yarn: FallingBlockEntity.tick, ramo servidor, depois de setBlockState bem-sucedido e descarte da falling entity, chama onLanding; onDestroyedOnLanding é callback separado (não prometer conversão quando bigorna destruída/falha de colocação). Listener Apotheosis consulta ItemEntity em new AABB(pos), caixa unitária [x,x+1] × [y,y+1] × [z,z+1]; seleção por interseção da caixa da entidade, não raio ou inventário. Para cada stack cujo item é GEM, substitui stack por ItemStack(GEM_DUST, count original); 1 pó por gema independentemente da raridade/pureza, todos os stacks elegíveis, componentes específicos da gema não copiados. Não dá item diretamente ao jogador, não checa proprietário, não usa RNG, não consome mana ou XP, sem cooldown e sem duração. A bigorna sofre regras normais de queda do host; não há custo adicional cobrado pela rota. Nenhum dano ou efeito de status produzido por este listener. Não confundir com menu de salvaging ou gem cutting.

## Boundary

Evento externo de landing e entidade de item existente são produtores/consumidores. Nenhum check explícito de lado no listener; autoridade da rota vanilla é a emissão server de onLand, não inferir para emissores de terceiros. Evitar segunda conversão em evento de impacto; respeitar perda de componentes e não prometer benefício de pureza.

## Authority e limites

Contrato estático do comportamento nativo; não criar chamada paralela nem duplicar efeito. `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária ou QA física. Reprodução e fontes em [dossiê](../EVIDENCE-8.9.0-MOB-LIFECYCLE-GEM-SMASHING.md).

## Versão declarada 8.8.0 — contrato estático ativo

AdventureEvents 8.8.0 a932667f comparado ao 8.9.0 43efeef6: adições de anti-gravity arrow e toggles, gemSmashing inalterado. Apoth.java 8.8.0 confirma GEM/GEM_DUST. Placebo 9.9.2 d0ca04e61ff805461fbc957e38f3f3741e18cdae: AnvilLandEvent a1d41423 e AnvilBlockMixin 1dbd3aae iguais a 9.9.4. Mesma rota host e conversão 1:1.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
