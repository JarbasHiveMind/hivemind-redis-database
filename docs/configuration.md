# Configure the Redis database
<!-- agent-hint
covers: how to select the backend and which settings it takes
source: hivemind_redis_database/__init__.py, hivemind_redis_database/migration.py, pyproject.toml
generated: no
verify: python3 -c 'import re,sys,json; import fakeredis,redis; S=fakeredis.FakeServer(); redis.StrictRedis=lambda *a,**k: fakeredis.FakeStrictRedis(server=S,decode_responses=True); t=open(sys.argv[1]).read(); [json.loads(b) for b in re.findall(r"^```json\n(.*?)^```",t,re.S|re.M)]; [exec(c,{}) for c in re.findall(r"^```python\n(.*?)^```",t,re.S|re.M)]' docs/configuration.md
see: operations.md
-->

This page tells you how to connect the backend to one Redis server, to a cluster and over TLS.

## Example

```json
{
  "database": {
    "module": "hivemind-redis-db-plugin",
    "hivemind-redis-db-plugin": {
      "name": "clients",
      "subfolder": "hivemind-core",
      "host": "127.0.0.1",
      "port": 6379
    }
  }
}
```

Put this block in `~/.config/hivemind-core/server.json`, then restart hivemind-core. `hpm set database hivemind-redis-db-plugin` sets `database.module` for you.

## Redis Cluster

```json
{
  "database": {
    "module": "hivemind-redis-db-plugin",
    "hivemind-redis-db-plugin": {
      "cluster_nodes": [
        {"host": "redis-node1", "port": 6379},
        {"host": "redis-node2", "port": 6379},
        {"host": "redis-node3", "port": 6379}
      ],
      "cluster_hash_tag": "clients",
      "password": "your_password"
    }
  }
}
```

The backend uses cluster mode when you give `cluster_nodes`, or when the server at `host` reports that it is a cluster. Set `cluster_hash_tag` on a cluster that holds no records. Read [Cluster](cluster_consistency.md) before you add it to a cluster that holds records.

## TLS

```json
{
  "database": {
    "module": "hivemind-redis-db-plugin",
    "hivemind-redis-db-plugin": {
      "host": "redis.example.com",
      "port": 6380,
      "use_ssl": true,
      "ssl_certfile": "/path/to/client.crt",
      "ssl_keyfile": "/path/to/client.key",
      "ssl_ca_certs": "/path/to/ca.crt"
    }
  }
}
```

## Settings

| Setting | Default | Effect |
| :--- | :--- | :--- |
| `name` | `"clients"` | A field of the hivemind-core database contract. It does not change the keys. |
| `subfolder` | `"hivemind-core"` | A field of the contract. It does not change the keys. |
| `index_prefix` | `"client"` | The prefix of all Redis keys. |
| `host` | `"127.0.0.1"` | Redis host. |
| `port` | `6379` | Redis port. |
| `db` | `0` | Database number. A cluster ignores it. |
| `username` | `"default"` | Redis ACL user. |
| `password` | none | Redis password. |
| `cluster_nodes` | none | List of `{"host": ..., "port": ...}` start nodes. |
| `cluster_hash_tag` | none | Puts all keys in one cluster slot. It cannot contain `{` or `}`. |
| `max_connections` | `50` | Size of the connection pool. |
| `retry_attempts` | `3` | Retries after a connection error or a timeout. |
| `retry_delay` | `0.1` | Base of the exponential wait between retries, in seconds. |
| `use_ssl` | `false` | Use TLS. |
| `ssl` | none | Another name for `use_ssl`. It wins when you set it. |
| `ssl_certfile`, `ssl_keyfile`, `ssl_ca_certs` | none | Client certificate, client key and CA file. |
| `ssl_cert_reqs` | `"required"` | `"required"`, `"optional"` or `"none"`. |
| `ssl_check_hostname` | `true` | Check the host name. `ssl_cert_reqs="none"` turns it off. |
| `admission_record_ttl` | `60` | Life of a cached admission record in Redis, in seconds. |
| `api_key_cache_ttl` | `0.0` | Life of the in-process cache, in seconds. `0` turns it off. |
| `api_key_cache_size` | `2048` | Entries in the in-process cache. |

A value out of range raises `ValueError` at start.

---
[Home](index.md) · [Operations →](operations.md)
