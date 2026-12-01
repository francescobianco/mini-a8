import os, sys, termios, time, select
baud = int(sys.argv[1]); dur = float(sys.argv[2]); out = sys.argv[3]
spd = getattr(termios, 'B%d' % baud)
fd = os.open('/dev/ttyUSB0', os.O_RDWR|os.O_NOCTTY|os.O_NONBLOCK)
a = termios.tcgetattr(fd); a[0]=0; a[1]=0; a[3]=0
a[2] = termios.CS8|termios.CREAD|termios.CLOCAL; a[4]=a[5]=spd
termios.tcsetattr(fd, termios.TCSANOW, a); termios.tcflush(fd, termios.TCIFLUSH)
total = 0; end = time.time()+dur
with open(out, 'w', buffering=1) as f:
    f.write(f"start {time.strftime('%H:%M:%S')} @ {baud}\n")
    while time.time() < end:
        r,_,_ = select.select([fd],[],[],0.5)
        if not r: continue
        time.sleep(0.05)
        d = os.read(fd, 4096); total += len(d)
        txt = ''.join(chr(c) if 32 <= c < 127 else '.' for c in d)
        f.write(f"{time.strftime('%H:%M:%S')} [{len(d)}] {d.hex(' ')}  |{txt}|\n")
    f.write(f"stop {time.strftime('%H:%M:%S')} totale {total} byte\n")
