# Current time from the internet (NTP) and the difference to the Amiga clock.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import socket, struct, time

host = input("NTP server [pool.ntp.org]: ") or "pool.ntp.org"
zone = int(input("Time zone - hours from UTC [1]: ") or 1)
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    if hasattr(s, "settimeout"):
        s.settimeout(5)
    s.sendto(b"\x1b" + 47 * b"\0", socket.getaddrinfo(host, 123)[0][-1])
    d = s.recvfrom(48)[0]
    secs = struct.unpack(">I", d[40:44])[0] + zone * 3600
    days, rest = divmod(secs, 86400)
    year = 1900
    while True:
        n = 366 if year % 4 == 0 and (year % 100 or year % 400 == 0) else 365
        if days < n:
            break
        days -= n
        year += 1
    month = 0
    feb = 29 if n == 366 else 28
    for size in (31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
        if days < size:
            break
        days -= size
        month += 1
    print("Internet: %04d-%02d-%02d %02d:%02d:%02d" % (year, month + 1, days + 1, rest // 3600, rest // 60 % 60, rest % 60))
    print("Amiga:    %04d-%02d-%02d %02d:%02d:%02d" % time.localtime()[:6])
except OSError as e:
    print("Error:", e)
finally:
    s.close()
