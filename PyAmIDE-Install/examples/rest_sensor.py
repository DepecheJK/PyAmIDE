# Sensor with a REST API: the Amiga serves readings as JSON to other programs (e.g. Home Assistant).
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import gc, json, random, socket, time

temperature = 21.0
start = time.time()


def reading():
    global temperature
    temperature += (random.getrandbits(8) % 5 - 2) / 10
    return {"device": "amiga", "temperature": round(temperature, 1), "free_ram": gc.mem_free(),
            "uptime_s": int(time.time() - start)}


def response(request):
    parts = request.split(" ")
    path = parts[1] if len(parts) > 1 else ""
    if path == "/api/sensor":
        code, body = "200 OK", json.dumps(reading())
    else:
        code, body = "404 Not Found", json.dumps({"error": "use /api/sensor"})
    return "HTTP/1.0 %s\r\nContent-Type: application/json\r\nConnection: close\r\n\r\n%s" % (code, body)


def main():
    port = int(input("Port [8081]: ") or 8081)
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port))
    s.listen(2)
    print("http://<Amiga address>:%d/api/sensor  (Ctrl-C quits)" % port)
    try:
        while True:
            c, _ = s.accept()
            try:
                c.send(response(c.recv(512).decode()).encode())
            except OSError as e:
                print("Error:", e)
            finally:
                c.close()
    except KeyboardInterrupt:
        print("Done.")
    finally:
        s.close()


main()
