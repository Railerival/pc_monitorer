import psutil, os, time

p = psutil.Process(os.getpid())
print(time.strftime("%H:%M:%S", time.localtime(p.create_time())))
