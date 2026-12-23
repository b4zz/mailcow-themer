<?php
// Stands in for app/auth.php on your own computer: everybody is an administrator, and there is no Redis.
class FakeRedis {
  private $f = '/themer/data/fake-redis.json';
  function all() { return json_decode((string)@file_get_contents($this->f), true) ?: array(); }
  function get($k) { return $this->all()[$k] ?? false; }
  function del($k) { $a = $this->all(); unset($a[$k]); file_put_contents($this->f, json_encode($a)); }
}
function themer_auth() { return array(getenv('ROLE') === false ? 'admin' : getenv('ROLE'), 'test-token', new FakeRedis()); }
