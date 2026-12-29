import argparse
import json
import unittest
from unittest.mock import patch

from src import export as app


class TestExport(unittest.TestCase):
    def setUp(self):
        self.data = app.local(app.EX / "fixture.json")

    def test_no_network(self):
        parser = argparse.ArgumentParser()
        app.configure(parser)
        args = parser.parse_args([])
        args.authorized = False
        with patch.object(app, "read_api", side_effect=AssertionError):
            self.assertEqual(app.run(args)[0], app.local(app.EX / "report.json"))

    def test_gate(self):
        parser = argparse.ArgumentParser()
        app.configure(parser)
        args = parser.parse_args(["--item", "MLM1:4"])
        args.authorized = False
        with self.assertRaises(ValueError):
            app.run(args)

    def test_no_token(self):
        with (
            patch.dict(app.os.environ, {app.TOKEN_ENV_NAME: ""}),
            patch.object(
                app.http.client, "HTTPSConnection", side_effect=AssertionError
            ),
        ):
            with self.assertRaises(ValueError):
                app.read_api("/example")

    def test_stops(self):
        with (
            patch.dict(app.os.environ, {app.TOKEN_ENV_NAME: "mock"}),
            patch.object(app.http.client, "HTTPSConnection") as con,
        ):
            res = con.return_value.getresponse.return_value
            for status, mime, body in [
                (302, "text/html", b""),
                (401, "application/json", b"{}"),
                (403, "text/plain", b""),
                (429, "application/json", b"{}"),
                (200, "text/html", b"verify"),
                (200, "application/json", b'{"captcha":true}'),
                (200, "application/json", b"x" * 1000001),
            ]:
                res.status = status
                res.getheader.return_value = mime
                res.read.return_value = body
                with self.assertRaises(ValueError):
                    app.read_api("/example")
            self.assertEqual(con.call_count, 7)

    def test_transport(self):
        parser = argparse.ArgumentParser()
        app.configure(parser)
        args = parser.parse_args(["--item", "MLM1:4"])
        args.authorized = True
        with (
            patch.dict(app.os.environ, {app.TOKEN_ENV_NAME: "mock"}),
            patch.object(app.http.client, "HTTPSConnection") as con,
        ):
            res = con.return_value.getresponse.return_value
            res.status = 200
            res.getheader.return_value = "application/json"
            res.read.side_effect = [
                json.dumps(x).encode()
                for x in list(self.data["responses"].values())[:2]
            ]
            rows, meta = app.run(args)
            self.assertTrue(rows)
            self.assertEqual(meta["mode"], "api")
            calls = con.return_value.request.call_args_list
            self.assertEqual(calls[0].args[0], "GET")
            self.assertEqual(calls[0].kwargs["headers"]["Authorization"], "Bearer mock")
            self.assertEqual(
                calls[1].args[1], "/items/MLM1/sale_price?context=channel_marketplace"
            )

    def test_csv(self):
        self.assertEqual(app.cell("=2+2"), "'=2+2")

    def review(self):
        return app.compare(
            app.collect(
                app.specs(self.data["items"]), self.data["responses"].__getitem__
            ),
            app.local(app.EX / "previous.json"),
        )

    def test_pct(self):
        row = self.review()[0]
        self.assertEqual([row["discount_pct"], row["change_pct"]], ["20.00", "-5.88"])

    def test_pack(self):
        self.assertIsNone(self.review()[2]["change_pct"])

    def test_reference(self):
        self.assertIsNone(self.review()[-1]["discount_pct"])
        self.assertEqual(self.review()[-1]["change_pct"], "-5.95")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            app.specs(["MLM1:4", "MLM1:4"])

    def test_count(self):
        with self.assertRaises(ValueError):
            app.specs(["MLM%d:1" % n for n in range(6)])

    def test_mismatch(self):
        self.data["responses"]["/items/MLM1"]["id"] = "MLM2"
        with self.assertRaises(ValueError):
            self.review()

    def test_title(self):
        self.data["responses"]["/items/MLM1"]["title"] = "Changed"
        self.assertEqual(self.review()[0]["status"], "check_title")
