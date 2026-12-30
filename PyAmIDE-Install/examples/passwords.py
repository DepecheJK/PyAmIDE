# Password manager. The database is encrypted with a key from the master password (SHA-256).
# This is a teaching example: the cipher has had no security audit.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import hashlib, json, time, gc

DB = input("Database file [passwords.db]: ") or "passwords.db"


def sha(d):
    return hashlib.sha256(d).digest()


def derive(password, salt):
    k = password.encode() + salt
    for i in range(1000):
        k = sha(k + salt)
    return k


def crypt(data, key, nonce):
    out = bytearray(data)
    for i in range(0, len(out), 32):
        ks = sha(key + nonce + str(i).encode())
        for j in range(min(32, len(out) - i)):
            out[i + j] ^= ks[j]
    return bytes(out)


def mac(key, data):
    pad = sha(key + b"mac")
    return sha(pad + sha(pad + data))


def new_salt():
    seed = "%s %s %s" % (time.ticks_ms(), time.time(), gc.mem_free())
    return sha(seed.encode() + input("Press some random keys and Enter: ").encode())[:16]


def save(entries, key, salt):
    nonce = sha(salt + str(time.ticks_ms()).encode() + str(time.time()).encode())[:16]
    body = salt + nonce + crypt(json.dumps(entries).encode(), key, nonce)
    with open(DB, "wb") as f:
        f.write(mac(key, body) + body)


try:
    with open(DB, "rb") as f:
        raw = f.read()
except OSError:
    raw = None
if raw:
    tag, body = raw[:32], raw[32:]
    salt, nonce = body[:16], body[16:32]
    key = derive(input("Master password: "), salt)
    if mac(key, body) != tag:
        print("Wrong password or damaged database.")
        raise SystemExit
    entries = json.loads(crypt(body[32:], key, nonce).decode())
else:
    print("New database.")
    salt = new_salt()
    key = derive(input("Set a master password: "), salt)
    entries = {}
    save(entries, key, salt)

while True:
    cmd = input("\n(l)ist (a)dd (s)how (d)elete (g)enerate (q)uit: ")
    if cmd == "l":
        for n in sorted(entries):
            print(" ", n, "-", entries[n][0])
    elif cmd == "a":
        n = input("Name: ")
        entries[n] = [input("Login: "), input("Password: ")]
        save(entries, key, salt)
    elif cmd == "s":
        e = entries.get(input("Name: "))
        print("login: %s  password: %s" % tuple(e) if e else "None")
    elif cmd == "d":
        if entries.pop(input("Name: "), None):
            save(entries, key, salt)
    elif cmd == "g":
        abc = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789!@#$%+-"
        r = sha(key + str(time.ticks_ms()).encode())
        print("".join(abc[c % len(abc)] for c in r[:16]))
    elif cmd == "q":
        break
