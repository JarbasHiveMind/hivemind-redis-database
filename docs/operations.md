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

`hivemind-core list-clients` shows each client with its access key and password. A revoked client has the access key `revoked`.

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
assert db.sync()
```

Give `RedisDB` the settings from `server.json`, with `cluster_hash_tag` and `index_prefix` included. `sync()` reads all client records and builds the indexes and counters again. It also removes unfinished create markers and cached admission records. It returns `False` and logs the error when it fails. Run it after an interrupted write or a change that you made to the keys by hand.

## Move between backends

To copy a store into Redis on `127.0.0.1:6379`, use hivemind-core. This example copies the SQLite store, which is the default of hivemind-core:

```bash
hivemind-core migrate-db --from hivemind-sqlite-db-plugin --to hivemind-redis-db-plugin
hpm set database hivemind-redis-db-plugin
```

For a JSON store, omit `--from`, because its default is `hivemind-json-db-plugin`.

`migrate-db` ignores the `database` block of `server.json`. It uses only the default `name` and `subfolder`, so it reaches Redis only on `127.0.0.1:6379` without a password. It does not change `server.json`, so the second command selects Redis.

With hivemind-core 5.4.11a1 or later, the command copies nothing when the target holds a different access key under the same `client_id`. It also copies nothing when the target holds a source access key under another id. It names the ids. It keeps a target record that has the same id and access key. With `--replace`, the source wins. An access key that you revoked in the target can then work again.

For another Redis server, or for a store with a password or another name, use a script:

```python
from hivemind_plugin_manager import DatabaseFactory

src = DatabaseFactory.create("hivemind-sqlite-db-plugin")
dst = DatabaseFactory.create("hivemind-redis-db-plugin",
                             host="127.0.0.1", port=6379)
for client in src:
    if not dst.add_item(client):
        raise SystemExit(f"client {client.client_id} was not copied")
dst.commit()
```

The script replaces a target record that has the same `client_id`. `DatabaseFactory.create` passes only `name`, `subfolder`, `password`, `host` and `port`. For TLS, an ACL user, a database number or a cluster, build `RedisDB` with those settings.

With `hivemind-redis-database` 0.1.3a1 or later, a copy out of Redis includes the records of revoked clients. Each `client_id` stays in use. This is necessary because hivemind-core gives each added client the record count plus one as its `client_id`.

## Revoke a client

```bash
hivemind-core delete-client <client id>
```

With `hivemind-redis-database` 0.1.3a1 or later, the record keeps only the `client_id` and the access key `revoked`. All other fields go back to the `Client` defaults, so `allowed_types` and `metadata` are empty and `is_admin` is false. The backend drops the cached admission record, and a later lookup does not find the key.

hivemind-core uses its copy of the record of a connected client for up to 5 seconds. At the first message after that time, version 5.4.6a1 or later reads the revoked record and closes the connection. Version 5.4.17a1 or later also checks all connected clients every `revoke_check_interval` seconds (default `30`), so it closes a revoked client that sends nothing.

With `api_key_cache_ttl` above `0`, another process can accept a connection with the key until its cache entry ends.

## Troubleshooting

| Symptom | Cause and action |
| :--- | :--- |
| `ConnectionError` at start | Redis does not answer. Check `host`, `port`, the password and TLS. |
| `ValueError` at start | A setting is out of range. The message names it. |
| A log warning about cluster legacy mode | The cluster has no `cluster_hash_tag`. Read [Cluster](cluster_consistency.md). |
| `RuntimeError: Database schema version ... is newer` | A later hivemind-plugin-manager wrote the records. Upgrade the packages. |
| A `KeyError` with `'hivemind-redis-db-plugin' not found` | The package is not installed in the environment of hivemind-core, or it failed to import. Look for `Failed to load plugin entry point` in the log. |

---
[← Configuration](configuration.md) · [Home](index.md) · [Cluster →](cluster_consistency.md)
