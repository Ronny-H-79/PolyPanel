"""Zeitplan: Update auf ausgeschalteter Instanz laesst sie aus, Notstart greift nicht."""
from __future__ import annotations

import tempfile
import unittest
from datetime import datetime
from unittest import mock

from polypanel.instance import Instance
from polypanel.supervisor import Supervisor


class ZeitplanOfflineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.inst = Instance(name="Probe", directory=self.tmp.name)
        self.sup = Supervisor(self.inst)
        self.sup.state.clear()
        self.sup.state.update({"restarts": [], "last_size": 0, "seen_alive": False,
                               "last_scheduled": ""})

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_update_wenn_aus_bleibt_aus(self) -> None:
        antwort = {"ok": True, "restart": False, "stayed_off": True, "steps": []}
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=False), \
             mock.patch("polypanel.supervisor.runner.update_installed",
                        return_value=antwort) as upd:
            msg = self.sup.run_task({"action": "update", "time": "03:23"})
        self.assertIn("bleibt aus", msg)
        self.assertTrue(upd.call_args.kwargs.get("keep_stopped"))
        self.assertEqual(self.sup.state.get("update_stayed_off"),
                         datetime.now().strftime("%Y-%m-%d"))

    def test_update_wenn_an_startet_wieder(self) -> None:
        antwort = {"ok": True, "restart": True, "stayed_off": False, "steps": []}
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=True), \
             mock.patch("polypanel.supervisor.runner.update_installed",
                        return_value=antwort) as upd:
            msg = self.sup.run_task({"action": "update", "time": "03:23"})
        self.assertIn("Neustart", msg)
        self.assertTrue(upd.call_args.kwargs.get("keep_stopped"))
        self.assertNotIn("update_stayed_off", self.sup.state)

    def test_notstart_nach_offline_update_uebersprungen(self) -> None:
        self.sup.state["update_stayed_off"] = datetime.now().strftime("%Y-%m-%d")
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=False), \
             mock.patch("polypanel.supervisor.runner.start") as start:
            msg = self.sup.run_task({"action": "start", "time": "04:08"})
        self.assertIn("uebersprungen", msg)
        start.assert_not_called()

    def test_notstart_am_naechsten_tag_startet_wieder(self) -> None:
        self.sup.state["update_stayed_off"] = "2020-01-01"
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=False), \
             mock.patch("polypanel.supervisor.runner.start", return_value=1234):
            msg = self.sup.run_task({"action": "start", "time": "04:08"})
        self.assertIn("gestartet", msg)

    def test_notstart_bei_laufender_instanz(self) -> None:
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=True):
            msg = self.sup.run_task({"action": "start", "time": "04:08"})
        self.assertIn("laeuft bereits", msg)

    def test_notstart_bei_manuell_gestoppter_instanz(self) -> None:
        with open(self.inst.directory + ".stopped", "w") as fh:
            fh.write("2026-12-12 10:00:00")
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=False), \
             mock.patch("polypanel.supervisor.runner.start") as start:
            msg = self.sup.run_task({"action": "start", "time": "04:08"})
        self.assertIn("manuell gestoppt", msg)
        start.assert_not_called()

    def test_fehler_wird_gemeldet(self) -> None:
        antwort = {"ok": False, "restart": False, "stayed_off": False,
                   "steps": ["steamcmd exit 8"]}
        with mock.patch("polypanel.supervisor.runner.is_running", return_value=True), \
             mock.patch("polypanel.supervisor.runner.update_installed",
                        return_value=antwort):
            msg = self.sup.run_task({"action": "update", "time": "03:23"})
        self.assertIn("fehlgeschlagen", msg)
        self.assertIn("exit 8", msg)


if __name__ == "__main__":
    unittest.main()
