# Redis Cluster consistency
<!-- agent-hint
covers: why a hash tag gives transactions and how to move a cluster to one
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' docs/cluster_consistency.md
see: architecture.md
-->

One client uses several Redis keys. This page tells you how to keep their writes together in Redis Cluster.

## The two cluster modes

Without `cluster_hash_tag`, the keys of one client can be in different hash slots. This is the legacy mode. A write is not a transaction, so the backend writes only the client record. A search by `name` or `api_key` reads all records. RediSearch and the admission cache are off. `insert_item` still gives each client its own id, and a change with `replace_item_if_unchanged` or `touch_item` is still safe. `add_item` and `update_item` do not have this protection. But when two processes give one access key to two clients at the same time, both can succeed.

With `cluster_hash_tag`, all keys of the namespace contain the tag in braces, for example `client:{clients}:client:1`. They are in one slot, so each write is a transaction and the indexes work. The client list is small, so one slot holds it.

Do not add or change the tag on a cluster that holds records. The key names change, and the backend does not find the old records. Copy them first.

## Move to a hash tag

1. Stop all hivemind-core processes that write to the namespace.
2. Back up Redis.
3. Do a dry run. It copies no record. It prints the number of records and the source and target namespaces:

```bash
hivemind-redis-migrate-cluster \
  --config ~/.config/hivemind-core/server.json \
  --target-cluster-hash-tag clients \
  --dry-run
```

4. Copy the records:

```bash
hivemind-redis-migrate-cluster \
  --config ~/.config/hivemind-core/server.json \
  --target-cluster-hash-tag clients \
  --clear-target
```

5. Add `"cluster_hash_tag": "clients"` to `server.json`.
6. Start hivemind-core and check `list-clients`.
7. Keep the old keys until you are sure. To go back, remove the setting. The old keys do not get the changes that you make after the copy. A client that you revoke after the copy can connect again after you go back.

The tool copies the client records and then runs `sync()` on the target.

The tool opens the source namespace first, and this runs the [schema migration](architecture.md#schema-migration). In legacy cluster mode, the migration can fail with `CrossSlotTransactionError` when older records need a change. Then the tool copies no record, and a dry run fails too.

The same dry run from Python:

```python
from hivemind_redis_database import RedisDB
from hivemind_redis_database.migration import migrate_namespace

summary = migrate_namespace(RedisDB(), RedisDB(cluster_hash_tag="clients"),
                            dry_run=True)
print(summary.source_namespace, "->", summary.target_namespace)
```

## Options

| Option | Effect |
| :--- | :--- |
| `--config` | `server.json`, or a JSON file with the plugin settings. The file must be plain JSON, without comments. Required. |
| `--plugin-name` | Settings key to read. Default `hivemind-redis-db-plugin`. |
| `--target-cluster-hash-tag` | Tag of the target namespace. Required. |
| `--source-cluster-hash-tag` | Tag of the source, to move from one tag to another. |
| `--clear-target` | Delete the target keys before the copy. |
| `--dry-run` | Count the records and copy nothing. |

---
[← Operations](operations.md) · [Home](index.md) · [Architecture →](architecture.md)
