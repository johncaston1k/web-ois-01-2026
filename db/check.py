import subprocess as sp
import time

psql = ["docker", "compose", "exec", "-T", "db", "psql", "-XAt", "-U", "webois", "-d", "webois"]


def run(sql):
    return sp.check_output(psql + ["-v", "ON_ERROR_STOP=1", "-c", sql], text=True).strip()


rows = sp.check_output(psql + ["-v", "ON_ERROR_STOP=1", "-f", "/db/queries.sql"], text=True).splitlines()
print(*rows, sep="\n")
assert rows[:10] == ["IT-клуб|2", "Шахматный клуб|1", "Киноклуб|0",
                     "Глеб Ферзев|Шахматный клуб", "Ирина Котова|IT-клуб, Киноклуб",
                     "Анна Смирнова|2", "Борис Ковалёв|2", "Ауд. 214|4.75",
                     "Ауд. 101|4.00", "Коворкинг|2.00"]
assert [r.split("|")[0] for r in rows[10:]] == ["Как устроен поиск Яндекса", "Мастер-класс: Git без боли"]
for values, constraint in [("1,6,6", "reviews_rating_range"), ("1,4,4", "reviews_one_per_student"),
                           ("999,6,5", "reviews_event_fk")]:
    sql = f"INSERT INTO reviews(event_id,user_id,rating) VALUES ({values});"
    r = sp.run(psql + ["-c", sql], capture_output=True, text=True)
    print(sql, r.stderr, sep="\n")
    assert r.returncode and constraint in r.stderr

for uid, end in [(6, "COMMIT"), (7, "ROLLBACK")]:
    insert = f"INSERT INTO registrations(event_id,user_id) VALUES (2,{uid});"
    a = sp.Popen(psql, stdin=sp.PIPE, stdout=sp.PIPE, text=True)
    a.stdin.write("BEGIN; " + insert + " SELECT pg_backend_pid();\n")
    a.stdin.flush()
    assert a.stdout.readline().strip() == "BEGIN"
    assert a.stdout.readline().strip() == "INSERT 0 1"
    pid = int(a.stdout.readline())
    b = sp.Popen(psql + ["-c", "BEGIN; " + insert + " COMMIT;"], stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
    try:
        for i in range(20):
            if run(f"SELECT count(*) FROM pg_stat_activity WHERE {pid}=ANY(pg_blocking_pids(pid))") == "1":
                break
            time.sleep(.1)
        else:
            raise AssertionError("Нет ожидающего процесса")
        print(uid, "B ждёт A", end)
        a.communicate(end + ";\n", timeout=10)
        out = b.communicate(timeout=10)[0]
        print(out)
        assert ("registrations_one_active" in out if uid == 6 else "INSERT 0 1" in out)
        assert run(f"SELECT count(*) FROM registrations WHERE event_id=2 AND user_id={uid}") == "1"
    finally:
        if a.poll() is None:
            a.stdin.close()
