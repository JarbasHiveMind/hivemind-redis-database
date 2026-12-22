# Operate the Redis database
<!-- agent-hint
covers: how to back up, repair, move and troubleshoot the Redis store
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' docs/operations.md
see: cluster_consistency.md
-->

This page covers the daily work on the records in Redis. The records hold passwords in plain text, so protect the server and its snapshots.

## Look at the records

`hivemind-core list-clients` shows the active clients with their access keys and passwords.

## Back up and restore

Use the persistence of your Redis deployment (RDB or AOF). To start a snapshot by hand:

```bash
redis-cli BGSAVE
redis-cli CONFIG GET dir
```

## Check and repair

```python
from hivemind_redis_database import RedisDB

db = RedisDB(host="127.0.0.1", port=6379)
assert db.health_check()
db.sync()
```

`sync()` reads all client records and builds the indexes and counters again. Run it after an interrupted write or a change that you made to the keys by hand.

## Move between backends

To copy a JSON store into Redis on `127.0.0.1:6379`, use hivemind-core:

```bash
hivemind-core migrate-db --to hivemind-redis-db-plugin
```

It does not change `server.json`, and it reads only the default `name` and `subfolder`. For another server or another source, use a script:

```python
from hivemind_plugin_manager import DatabaseFactory

src = DatabaseFactory.create("hivemind-sqlite-db-plugin")
dst = DatabaseFactory.create("hivemind-redis-db-plugin",
                             host="127.0.0.1", port=6379)
for client in src:
    dst.add_item(client)
dst.commit()
```

A copy out of Redis leaves out revoked clients. hivemind-core gives a new client the record count plus one as its `client_id`, so a later `add-client` can replace a copied client ([issue 64](https://github.com/JarbasHiveMind/hivemind-redis-database/issues/64)).

## Revoke a client

`hivemind-core delete-client` clears the access key, name and password, and drops the cached admission record. A running server sees the revoke at its next lookup. With `api_key_cache_ttl` above `0`, another process can accept the key until its cache entry ends.

## Troubleshooting

| Symptom | Cause and action |
| :--- | :--- |
| `ConnectionError` at start | Redis does not answer. Check `host`, `port`, the password and TLS. |
| `ValueError` at start | A setting is out of range. The message names it. |
| A log warning about cluster legacy mode | The cluster has no `cluster_hash_tag`. Read [Cluster](cluster_consistency.md). |
| `RuntimeError: Database schema version ... is newer` | A later hivemind-plugin-manager wrote the records. Upgrade the packages. |
| `KeyError: 'hivemind-redis-db-plugin' not found` | The package is not installed in the environment that runs hivemind-core. |

---
[← Configuration](configuration.md) · [Home](index.md) · [Cluster →](cluster_consistency.md)
