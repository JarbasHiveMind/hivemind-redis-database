"""A copy out of Redis keeps the records of revoked clients.

hivemind-core gives a new client the number of records plus one. A copy with
fewer records than its highest id gives an id a second time, and the new
client replaces an existing one. fakeredis stands in for the Redis server.
"""
import json
from unittest import mock

import fakeredis
import pytest
import redis
from click.testing import CliRunner
from hivemind_core.database import ClientDatabase
from hivemind_core.scripts import hmcore_cmds
from hivemind_plugin_manager.database import Client

from hivemind_redis_database import RedisDB

REDIS = "hivemind-redis-db-plugin"
SQLITE = "hivemind-sqlite-db-plugin"


@pytest.fixture(params=[False, True], ids=["single", "legacy-cluster"])
def source(request, tmp_path, monkeypatch):
    """A Redis store with the clients a, b and c, where a is revoked."""
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
    server = fakeredis.FakeServer()

    def connect(self):
        return fakeredis.FakeStrictRedis(server=server, decode_responses=True)

    with mock.patch.object(RedisDB, "_create_single_connection", connect), \
            mock.patch.object(RedisDB, "_legacy_cluster_mode",
                              lambda self: request.param):
        db = RedisDB()
        for client_id, key in enumerate(("key-a", "key-b", "key-c"), start=1):
            assert db.add_item(Client(client_id=client_id, api_key=key,
                                      name=key[-1], password=f"pw-{key}"))
        assert db.delete_item(db.get_client_by_id(1))
        yield db


def test_client_added_after_migrate_db_gets_a_free_id(source):
    result = CliRunner().invoke(
        hmcore_cmds, ["migrate-db", "--from", REDIS, "--to", SQLITE])
    assert result.exit_code == 0, result.output

    target = ClientDatabase(config={"module": SQLITE})
    with target:
        assert target.add_client("d", "key-d", password="pw-key-d")
    assert {c.client_id: c.api_key for c in target} == {
        1: "revoked", 2: "key-b", 3: "key-c", 4: "key-d"}
    assert target.get_client_by_api_key("key-a") is None


def test_iteration_does_not_make_a_revoked_client_known(source):
    records = {c.client_id: c for c in source}
    assert {i: c.api_key for i, c in records.items()} == {
        1: "revoked", 2: "key-b", 3: "key-c"}
    assert records[1].password is None
    assert "key-a" not in json.dumps([c.serialize() for c in source])

    for key in ("key-a", "revoked"):
        assert source.get_client_by_api_key(key) is None
        assert source.search_by_value("api_key", key) == []
    assert source.search_by_value("name", "a") == []
    assert source.get_client_by_api_key("key-b").client_id == 2


def test_grants_of_a_record_revoked_by_an_earlier_release_are_not_copied(source):
    """Earlier releases left the grants and the key material in the record."""
    source.redis.set(source._client_key(1), Client(
        client_id=1, api_key="revoked", is_admin=True,
        allowed_types=["speak"], metadata={"noise_psk": "00"}).serialize())
    result = CliRunner().invoke(
        hmcore_cmds, ["migrate-db", "--from", REDIS, "--to", SQLITE])
    assert result.exit_code == 0, result.output

    for db in (source, ClientDatabase(config={"module": SQLITE})):
        record = db.get_client_by_id(1)
        assert record.api_key == "revoked"
        assert record.is_admin is False
        assert record.allowed_types == []
        assert record.metadata == {}


@pytest.mark.parametrize("fault", ["connection lost", "counter missing"])
def test_add_client_does_not_reuse_an_id_when_the_count_is_unknown(
        source, monkeypatch, fault):
    before = {c.client_id: c.api_key for c in source}
    if fault == "counter missing":
        source.redis.delete(source._counter_key())
    db = ClientDatabase(config={"module": REDIS})
    if fault == "counter missing":
        assert db.add_client("d", "key-d")
        assert {c.client_id: c.api_key for c in source} == {**before, 4: "key-d"}
        return

    def lost(*args, **kwargs):
        raise redis.ConnectionError("Connection lost")

    # only the count fails, and Redis answers again for the write
    get = db.db.redis.get
    monkeypatch.setattr(db.db.redis, "get", lambda key, *a: (
        lost() if key == db.db._counter_key() else get(key, *a)))
    monkeypatch.setattr(db.db, "_count_client_records", lost)
    with pytest.raises(redis.ConnectionError):
        db.add_client("d", "key-d")
    assert {c.client_id: c.api_key for c in source} == before


def test_add_item_counts_the_records_when_the_counter_is_missing(source):
    """migrate-db adds the clients of the source without a call to len()."""
    source.redis.delete(source._counter_key())
    db = ClientDatabase(config={"module": REDIS})
    assert db.db.add_item(Client(client_id=4, api_key="key-d", name="d"))
    assert len(db.db) == 4


def test_first_clients_of_an_empty_database_get_the_ids_1_and_2(source):
    source.redis.flushall()
    db = ClientDatabase(config={"module": REDIS})
    assert len(db.db) == 0
    assert db.add_client("a", "key-a")
    assert ClientDatabase(config={"module": REDIS}).add_client("b", "key-b")
    assert {c.client_id: c.api_key for c in db} == {1: "key-a", 2: "key-b"}
