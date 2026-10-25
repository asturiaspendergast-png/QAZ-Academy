from __future__ import annotations

import json
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from veracodex.errors import ManaLimitExceeded, MemoryNotFound, PermissionDenied
from veracodex.mana import ManaBudget
from veracodex.service import MemoryService
from veracodex.spellbook import Spellbook
from veracodex.ingestion import discover_text_files


class VeraCodexTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name) / "data"
        self.service = MemoryService(self.home)
        self.book = Spellbook(self.service)
        self.read = {"memory.read", "memory.audit", "memory.export"}
        self.write = {"memory.write"}

    def inscribe(self, content: str, **kwargs):
        return self.service.inscribe_memory(content=content, **kwargs)["record"]

    def test_verbatim_round_trip_and_search_explanation(self):
        text = "Vera keeps the ORIGINAL evidence.\nDo not paraphrase this line."
        record = self.inscribe(text, kind="source", source="unit test", verification="source_supported")
        self.assertEqual(record["content"], text)
        result = self.service.recall_memory(query="original evidence", limit=5)
        self.assertEqual(result["match_count"], 1)
        hit = result["results"][0]
        self.assertEqual(hit["memory_id"], record["memory_id"])
        self.assertIn("original", hit["retrieval"]["matched_terms"])
        self.assertEqual(hit["verification"], "source_supported")

    def test_revisions_preserve_previous_snapshot_and_hash(self):
        record = self.inscribe("A draft note.", kind="project", source="user", verification="user_stated")
        self.service.revise_memory(memory_id=record["memory_id"], reason="Clarified wording", content="A corrected note.")
        with self.service.db.connect() as connection:
            row = connection.execute("SELECT revision_number, snapshot_json, reason FROM memory_revisions").fetchone()
        snapshot = json.loads(row["snapshot_json"])
        self.assertEqual(row["revision_number"], 1)
        self.assertEqual(snapshot["content"], "A draft note.")
        self.assertEqual(row["reason"], "Clarified wording")
        current = self.service.inspect_memory(record["memory_id"])
        self.assertEqual(current["revision"], 2)
        self.assertEqual(current["content"], "A corrected note.")
        self.assertTrue(self.service.audit_memory()["ok"])

    def test_conflicts_are_explicit_and_not_auto_resolved(self):
        a = self.inscribe("The release uses interface A.", kind="project", verification="source_supported")
        b = self.inscribe("The release uses interface B.", kind="project", verification="hypothesis")
        self.service.link_memories(memory_id=a["memory_id"], related_id=b["memory_id"], relation="contradicts", reason="Different source notes")
        report = self.service.list_conflicts()
        self.assertEqual(report["conflict_count"], 1)
        self.assertIn("does not silently", report["resolution_policy"])
        self.assertEqual(self.service.audit_memory()["conflict_pairs"], 1)

    def test_mobius_cycle_flips_orientation_and_keeps_history(self):
        self.inscribe("Möbius cycle state is persisted after recall.", kind="project", verification="user_stated")
        first = self.service.run_mobius_cycle(query="Möbius cycle state", limit=5)
        restarted = MemoryService(self.home)
        self.assertEqual(restarted.status()["mobius"]["completed_cycles"], 1)
        second = restarted.run_mobius_cycle(query="Möbius cycle state", limit=5)
        self.assertEqual(first["cycle_number"], 1)
        self.assertEqual(first["starting_orientation"], "forward")
        self.assertEqual(first["next_orientation"], "reverse")
        self.assertEqual(second["cycle_number"], 2)
        self.assertEqual(second["starting_orientation"], "reverse")
        self.assertEqual(second["next_orientation"], "forward")
        status = self.service.status()
        self.assertEqual(status["mobius"]["completed_cycles"], 2)
        self.assertEqual(status["mobius"]["persisted_cycle_records"], 2)
        self.assertEqual(status["records"], 1)

    def test_permission_ward_prevents_handler_execution(self):
        with self.assertRaises(PermissionDenied):
            self.book.invoke("spell_erase_memory", {"memory_id": "missing", "reason": "test"}, grants=self.read)
        self.assertEqual(self.service.status()["records"], 0)
        with self.service.db.connect() as connection:
            event = connection.execute("SELECT status FROM mana_events ORDER BY mana_id DESC LIMIT 1").fetchone()
        self.assertEqual(event["status"], "denied_permission")

    def test_mana_ward_denies_write_before_record_is_created(self):
        tiny_budget = ManaBudget(compute_units=1, storage_bytes=10, time_ms=1, network_bytes=0)
        tiny_book = Spellbook(self.service, budget=tiny_budget)
        with self.assertRaises(ManaLimitExceeded):
            tiny_book.invoke("spell_inscribe_memory", {"content": "large enough to exceed the tiny cap"}, grants=self.write)
        self.assertEqual(self.service.status()["records"], 0)

    def test_erase_removes_content_but_not_a_content_copy_in_audit_event(self):
        record = self.inscribe("DO_NOT_RETAIN_THIS_BODY", kind="semantic", sensitivity="private")
        result = self.service.erase_memory(memory_id=record["memory_id"], reason="user requested removal")
        self.assertTrue(result["erased"])
        with self.assertRaises(MemoryNotFound):
            self.service.inspect_memory(record["memory_id"])
        with self.service.db.connect() as connection:
            audit = connection.execute("SELECT details_json FROM audit_events WHERE event_type = 'memory.erased'").fetchone()
        self.assertNotIn("DO_NOT_RETAIN_THIS_BODY", audit["details_json"])

    def test_export_excludes_restricted_records_by_default(self):
        normal = self.inscribe("normal record", sensitivity="local")
        restricted = self.inscribe("restricted body", sensitivity="restricted")
        path = self.home.parent / "export.json"
        result = self.service.export_bundle(path)
        bundle = json.loads(path.read_text(encoding="utf-8"))
        ids = {item["memory_id"] for item in bundle["records"]}
        self.assertIn(normal["memory_id"], ids)
        self.assertNotIn(restricted["memory_id"], ids)
        self.assertEqual(result["records_exported"], 1)

    def test_backup_is_reopenable(self):
        self.inscribe("backup survives", kind="semantic")
        target = self.home.parent / "backup.sqlite3"
        self.service.backup_memory(target)
        restored = MemoryService(self.home.parent / "restored")
        # Verify the backup file has a consistent SQLite schema and record table.
        import sqlite3
        with closing(sqlite3.connect(target)) as connection:
            self.assertEqual(connection.execute("SELECT COUNT(*) FROM memories").fetchone()[0], 1)
            self.assertEqual(connection.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        self.assertEqual(restored.status()["records"], 0)


    def test_file_ingestion_is_idempotent_and_tracks_source_revisions(self):
        from veracodex.ingestion import ingest_text_file

        source_root = self.home.parent / "sample-project"
        source_root.mkdir()
        source_file = source_root / "notes.md"
        source_file.write_bytes(b"First version of a project note.\r\nRetain the source text.")
        discovery = discover_text_files(source_root)
        self.assertEqual(discovery["candidate_count"], 1)
        candidate = discovery["candidates"][0]
        args = {
            "path": candidate.path,
            "source_label": candidate.source_label,
            "relative_path": candidate.relative_path,
            "scope": "sample-project",
            "kind": "source",
            "sensitivity": "local",
            "verification": "unverified",
            "tags": ["imported"],
        }
        first = self.book.invoke("spell_ingest_text_file", args, grants={"memory.ingest"})
        second = self.book.invoke("spell_ingest_text_file", args, grants={"memory.ingest"})
        self.assertTrue(first["created"])
        self.assertTrue(second["unchanged"])
        self.assertEqual(first["record"]["content"], "First version of a project note.\r\nRetain the source text.")

        source_file.write_text("Updated version of the project note.", encoding="utf-8")
        revised_candidate = discover_text_files(source_root)["candidates"][0]
        args.update({"path": revised_candidate.path, "relative_path": revised_candidate.relative_path})
        third = self.book.invoke("spell_ingest_text_file", args, grants={"memory.ingest"})
        self.assertTrue(third["created"])
        self.assertEqual(third["supersedes_ids"], [first["record"]["memory_id"]])
        links = self.service.list_conflicts()
        self.assertEqual(links["conflict_count"], 0)
        with self.service.db.connect() as connection:
            relation = connection.execute("SELECT relation FROM memory_links WHERE memory_id = ?", (third["record"]["memory_id"],)).fetchone()
        self.assertEqual(relation["relation"], "supersedes")

    def test_ingestion_discovery_skips_secrets_and_hidden_paths_by_default(self):
        source_root = self.home.parent / "scan-root"
        (source_root / ".git").mkdir(parents=True)
        (source_root / "docs").mkdir()
        (source_root / "docs" / "guide.md").write_text("safe guide", encoding="utf-8")
        (source_root / ".env").write_text("SECRET=value", encoding="utf-8")
        (source_root / "id_rsa").write_text("private key", encoding="utf-8")
        (source_root / ".git" / "ignored.md").write_text("should not import", encoding="utf-8")
        (source_root / "image.png").write_bytes(b"\x89PNG\r\n\x00")
        report = discover_text_files(source_root)
        self.assertEqual(report["candidate_count"], 1)
        self.assertEqual(report["candidates"][0].relative_path, "docs/guide.md")
        self.assertGreaterEqual(report["skipped"].get("sensitive_name", 0) + report["skipped"].get("hidden_file", 0), 2)

    def test_spell_manifest_is_explicit_and_closed(self):
        names = {spell["name"] for spell in self.book.list_spells()}
        self.assertIn("spell_inscribe_memory", names)
        self.assertIn("spell_run_mobius_cycle", names)
        self.assertNotIn("eval", names)
        from veracodex.errors import SpellNotFound
        with self.assertRaises(SpellNotFound):
            self.book.invoke("nonexistent_spell", {}, grants=self.read)


if __name__ == "__main__":
    unittest.main(verbosity=2)
