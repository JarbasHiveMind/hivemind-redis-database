# Redis database architecture
<!-- agent-hint
covers: the key layout, the lookups, the caches, the schema migration and the methods
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' docs/architecture.md
see: index.md
-->

`RedisDB` implements the `AbstractRemoteDB` contract of [hivemind-plugin-manager](https://github.com/JarbasHiveMind/hivemind-plugin-manager) on redis-py. Its entry point is `hivemind-redis-db-plugin` in the `hivemind.database` group.

## Keys

All keys start with `index_prefix`, and with `{tag}` after it when `cluster_hash_tag` is set.

| Key | Type | Content |
| :--- | :--- | :--- |
| `client:client:<id>` | string | The client record as JSON. It is the source of truth. |
| `client:name:<name>` | set | Ids with this name. |
| `client:api_key:<key>` | set | Ids with this access key. |
| `client:idx:<id>` | hash | `name` and `api_key`, for RediSearch. |
| `client:api_key_record:<key>` | string | Cached record for admission. It expires. |
| `client:count` | string | Number of records, revoked ones included. |
| `client:id_seq` | string | The last id that `insert_item` gave, or the sequence for a record that comes without an id. |
| `client:schema_version` | string | Schema version of the namespace. |

## Lookups

`get_client_by_id` reads one key. `get_client_by_api_key` reads the cached admission record. When there is none, it looks up the id, reads the record and writes the cache. Each add, update or revoke drops the cached record of the client. With `api_key_cache_ttl` above `0`, the process also keeps the result of a lookup in memory. Legacy cluster mode has neither cache, and it reads all records.

A search by `name` or `api_key` uses RediSearch when the server has the module. It uses the sets when the server has no module or RediSearch finds nothing. Both are exact matches. A search on another field reads all records, and so does each search in legacy cluster mode.

## Writes of two processes

`insert_item`, `replace_item_if_unchanged` and `touch_item` are safe when two processes write at the same time, on one machine or on more. Each one watches the keys that it reads (`WATCH`), and Redis refuses the write when another process changed one of them. The backend then reads again. When the connection is lost, the method raises the error of redis-py. The change can be stored in that case, when only the answer was lost. `remove_client` uses the same transaction, but it returns `False` when the connection is lost. The revoke can be stored in that case too, so call it again when the connection is back. It also returns `False` when no record has this id. `add_item` and `update_item` replace the whole record, so they can undo a change that another process made after the read.

In legacy cluster mode, one part is weaker. See [Redis Cluster consistency](cluster_consistency.md#the-two-cluster-modes).

## Schema migration

The schema version that hivemind-plugin-manager defines is `2` (`AbstractDB.SCHEMA_VERSION`). At start, the backend moves `intent_blacklist` and `skill_blacklist` of an older record into `metadata` and removes `message_blacklist`. It then writes `client:schema_version`. It writes all of these in one transaction. In legacy cluster mode, this transaction fails with `CrossSlotTransactionError` when the keys are in more than one hash slot, and the backend does not start. A namespace with a higher version stops the backend with a `RuntimeError`.

## Methods

| Method | Behaviour |
| :--- | :--- |
| `add_item(client)` | Stores a record. An id that exists is updated. Returns `False` and logs on an error. |
| `insert_item(client)` | Stores a client under a new id and returns the id. Raises `KeyInUseError` when a client holds the access key. |
| `replace_item_if_unchanged(old, new)` | Writes `new` when the record still equals `old`, `last_seen` excepted. Returns `False` when it changed. Raises `KeyInUseError` when another client holds the new access key. |
| `touch_item(client_id, api_key, last_seen)` | Writes `last_seen` when the record holds the access key. |
| `update_item(client)` | Calls `add_item`. |
| `update_client(client)` | Changes an existing record only. |
| `delete_item(client)`, `remove_client(client_id)` | Revoke: the record keeps only the `client_id` and the access key `revoked`. |
| `get_client_by_api_key`, `search_by_value` | Leave out revoked clients. |
| Iteration | Gives each record, revoked ones included. |
| `get_client_by_id`, `refresh` | Return a revoked record too. |
| `len(db)` | Number of records, revoked ones included. Raises when the read fails. |
| `sync()` | Builds indexes and counters again from the records. Returns `False` when it fails. |
| `health_check()` | Pings the server. Returns `True` or `False`. |

A backend of your own uses the same contract. See [Authoring a database backend plugin](https://github.com/JarbasHiveMind/hivemind-sqlite-database/blob/dev/docs/operations.md#authoring-a-database-backend-plugin).

## Example

```python
from hivemind_redis_database import RedisDB

db = RedisDB(index_prefix="example")
print(db.health_check())
```

---
[← Cluster](cluster_consistency.md) · [Home](index.md)
