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
| `client:id_seq` | string | Sequence for a record that comes without an id. |
| `client:schema_version` | string | Schema version of the namespace. |

## Lookups

`get_client_by_id` reads one key. `get_client_by_api_key` reads the cached admission record. When there is none, it looks up the id, reads the record and writes the cache. Each write to a client drops its cached record.

A search by `name` or `api_key` uses RediSearch when the server has the module, and the sets when it does not. Both are exact matches. A search on another field reads all records.

## Schema migration

The version of hivemind-plugin-manager is `2`. At start, the backend moves `intent_blacklist` and `skill_blacklist` of an older record into `metadata` and removes `message_blacklist`. It then writes `client:schema_version`. A namespace with a higher version stops the backend with a `RuntimeError`.

## Methods

| Method | Behaviour |
| :--- | :--- |
| `add_item(client)` | Stores a record. An id that exists is updated. Returns `False` and logs on an error. |
| `update_item(client)` | Calls `add_item`. |
| `update_client(client)` | Changes an existing record only. |
| `delete_item`, `remove_client(id)` | Revoke: clear the access key, name and password. The record stays. |
| `search_by_value`, iteration | Leave out revoked clients. |
| `get_client_by_id` | Returns a revoked record too. |
| `len(db)` | Number of records, revoked ones included. |
| `sync()` | Builds indexes and counters again from the records. |
| `health_check()` | Pings the server. |

A backend of your own uses the same contract. See [Authoring a database backend plugin](https://github.com/JarbasHiveMind/hivemind-sqlite-database/blob/dev/docs/operations.md#authoring-a-database-backend-plugin).

## Example

```python
from hivemind_redis_database import RedisDB

db = RedisDB(index_prefix="example")
print(db.health_check())
```

---
[← Cluster](cluster_consistency.md) · [Home](index.md)
