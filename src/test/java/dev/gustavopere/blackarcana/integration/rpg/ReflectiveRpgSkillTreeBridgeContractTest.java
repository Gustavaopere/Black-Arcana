package dev.gustavopere.blackarcana.integration.rpg;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.gustavopere.blackarcana.api.ArcanaIntegrationAvailability;
import dev.gustavopere.blackarcana.api.ArcanaIntegrationCapability;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/**
 * Exercises the positive reflective paths of {@link ReflectiveRpgSkillTreeBridge}, which the
 * absent-mod tests cannot reach. The RPG mod is replaced by {@link FakeRpgSkillTree} through the
 * bridge's class resolver; players are passed as {@code null} through the package-private
 * projections because no Minecraft server exists in unit tests and the fakes ignore the player.
 */
class ReflectiveRpgSkillTreeBridgeContractTest {
    private static final String CORE_RUNTIME = "dev.gustavopere.rpgskilltree.runtime.CorePlayerProgressionRuntime";
    private static final String CORE_SNAPSHOT = "dev.gustavopere.rpgskilltree.core.CoreProgressionQuerySnapshot";
    private static final String ATTRIBUTE_RANKS = "dev.gustavopere.rpgskilltree.core.AttributeRanks";
    private static final String ATTRIBUTE_ID = "dev.gustavopere.rpgskilltree.core.AttributeId";
    private static final String PLAYER_RUNTIME = "dev.gustavopere.rpgskilltree.runtime.PlayerProgressionRuntime";
    private static final String MASTERY_AWARD = "dev.gustavopere.rpgskilltree.core.MasteryAward";
    private static final String QUEST_API = "dev.gustavopere.rpgskilltree.api.RpgQuestProgressionApi";
    private static final String QUEST_SNAPSHOT = "dev.gustavopere.rpgskilltree.core.QuestProgressionSnapshot";

    @BeforeEach
    void resetCounters() {
        FakeRpgSkillTree.reset();
    }

    @Test
    void faithfulStandInIsAvailableAndAdvertisesBothCapabilities() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApi.class);

        assertTrue(bridge.available());
        assertEquals(ArcanaIntegrationAvailability.AVAILABLE, bridge.availability());
        assertTrue(bridge.capabilities().contains(ArcanaIntegrationCapability.PROGRESSION_QUERY));
        assertTrue(bridge.capabilities().contains(ArcanaIntegrationCapability.MASTERY_AWARD));
    }

    @Test
    void generalQueryReadsOnlyThePublicApiAndProjectsMasteryAsInts() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApi.class);

        RpgProgressionQuery query = bridge.publicProjection(null);

        assertTrue(query.decision().allowed(), query.decision().detail());
        RpgProgressionSnapshot snapshot = query.snapshot().orElseThrow();
        assertEquals(7L, snapshot.level());
        assertEquals(4L, snapshot.attributeRank("intelligence"));
        assertEquals(2L, snapshot.attributeRank("determination"));
        assertEquals(0L, snapshot.attributeRank("strength"), "zero ranks are omitted");
        assertEquals(30, snapshot.masteryXp("black_arcana:casting"));
        assertEquals(250, snapshot.masteryXp("fire"));
        assertEquals(0, snapshot.masteryXp("unknown_lane"));
        assertEquals(1, FakeRpgSkillTree.PUBLIC_QUERIES.get());
        assertEquals(0, FakeRpgSkillTree.CORE_QUERIES.get(), "query() must not read the internal Core snapshot directly");
        assertEquals(0, FakeRpgSkillTree.MASTERY_AWARDS.get(), "a query must never award");
    }

    @Test
    void hazardQueryKeepsUsingTheCoreSnapshotAndNoMastery() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApi.class);

        RpgProgressionQuery query = bridge.hazardProjection(null);

        assertTrue(query.decision().allowed(), query.decision().detail());
        RpgProgressionSnapshot snapshot = query.snapshot().orElseThrow();
        assertEquals(7L, snapshot.level());
        assertEquals(4L, snapshot.attributeRank("intelligence"));
        assertTrue(snapshot.masteryExperience().isEmpty());
        assertEquals(1, FakeRpgSkillTree.CORE_QUERIES.get());
        assertEquals(0, FakeRpgSkillTree.PUBLIC_QUERIES.get());
    }

    @Test
    void bridgeDoesNotRequireTheSideEffectingProgressionAccessor() {
        // FakeRpgSkillTree.PlayerRuntime has no get(ServerPlayer), the accessor that can migrate and persist.
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApi.class);

        assertEquals(ArcanaIntegrationAvailability.AVAILABLE, bridge.availability());
        assertTrue(bridge.hazardProjection(null).decision().allowed());
        assertTrue(bridge.publicProjection(null).decision().allowed());
    }

    @Test
    void unsupportedContractVersionDisablesOnlyTheGeneralQuery() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApiV2.class);

        assertEquals(ArcanaIntegrationAvailability.AVAILABLE, bridge.availability());
        assertFalse(bridge.capabilities().contains(ArcanaIntegrationCapability.PROGRESSION_QUERY));
        assertTrue(bridge.capabilities().contains(ArcanaIntegrationCapability.MASTERY_AWARD));

        RpgProgressionQuery denied = bridge.query(UUID.randomUUID());
        assertFalse(denied.decision().allowed());
        assertEquals("rpg_query_api_unavailable", denied.decision().code());
        assertTrue(denied.decision().detail().contains("version 2"), denied.decision().detail());
        assertEquals(0, FakeRpgSkillTree.PUBLIC_QUERIES.get(), "an unsupported contract is never invoked");

        assertTrue(bridge.hazardProjection(null).decision().allowed(), "hazard resistance keeps working");
    }

    @Test
    void missingPublicApiDisablesOnlyTheGeneralQuery() {
        ReflectiveRpgSkillTreeBridge bridge = probe(null);

        assertEquals(ArcanaIntegrationAvailability.AVAILABLE, bridge.availability());
        assertFalse(bridge.capabilities().contains(ArcanaIntegrationCapability.PROGRESSION_QUERY));
        assertEquals("rpg_query_api_unavailable", bridge.query(UUID.randomUUID()).decision().code());
        assertEquals("rpg_query_api_unavailable", bridge.publicProjection(null).decision().code());
        assertTrue(bridge.hazardProjection(null).decision().allowed());
    }

    @Test
    void failureInsideThePublicApiIsDeniedNotThrown() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.ThrowingQuestApi.class);

        RpgProgressionQuery query = bridge.publicProjection(null);

        assertFalse(query.decision().allowed());
        assertEquals("rpg_query_failed", query.decision().code());
        assertEquals(1, FakeRpgSkillTree.PUBLIC_QUERIES.get());
    }

    @Test
    void masteryBeyondIntRangeIsDeniedInsteadOfTruncated() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.OversizedMasteryQuestApi.class);

        RpgProgressionQuery query = bridge.publicProjection(null);

        assertFalse(query.decision().allowed());
        assertEquals("rpg_query_failed", query.decision().code());
    }

    @Test
    void offlinePlayerIsDeniedWithoutTouchingThePublicApi() {
        ReflectiveRpgSkillTreeBridge bridge = probe(FakeRpgSkillTree.QuestApi.class);

        RpgProgressionQuery query = bridge.query(UUID.randomUUID());

        assertFalse(query.decision().allowed());
        assertEquals("rpg_player_unavailable", query.decision().code());
        assertEquals(0, FakeRpgSkillTree.PUBLIC_QUERIES.get());
    }

    /** Probes the bridge against the stand-in; {@code questApi == null} leaves the public API absent. */
    private static ReflectiveRpgSkillTreeBridge probe(Class<?> questApi) {
        Map<String, Class<?>> mapping = new HashMap<>();
        mapping.put(CORE_RUNTIME, FakeRpgSkillTree.CoreRuntime.class);
        mapping.put(CORE_SNAPSHOT, FakeRpgSkillTree.CoreSnapshot.class);
        mapping.put(ATTRIBUTE_RANKS, FakeRpgSkillTree.AttributeRanks.class);
        mapping.put(ATTRIBUTE_ID, FakeRpgSkillTree.AttributeId.class);
        mapping.put(PLAYER_RUNTIME, FakeRpgSkillTree.PlayerRuntime.class);
        mapping.put(MASTERY_AWARD, FakeRpgSkillTree.MasteryAward.class);
        if (questApi != null) {
            mapping.put(QUEST_API, questApi);
            mapping.put(QUEST_SNAPSHOT, FakeRpgSkillTree.QuestSnapshot.class);
        }
        return ReflectiveRpgSkillTreeBridge.probe(
            true,
            "1.0.0-alpha.6-dev",
            ignored -> null,
            name -> {
                Class<?> mapped = mapping.get(name);
                if (mapped == null) throw new ClassNotFoundException(name);
                return mapped;
            });
    }
}
