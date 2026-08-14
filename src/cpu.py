import psutil

cpu_freq = psutil.cpu_freq()
current_cpu_freq = cpu_freq.current #✅

cpu_percent = psutil.cpu_percent(interval = 3)
#print(cpu_percent) gives 6



# print(f"{current_cpu_freq:.2f}") # scpufreq(current=3436.1606666666667, min=1113.6370000000002, max=4056.819000000001)
# print(cpu_percent) # scputimes(user=0.0, nice=0.0, system=0.0, idle=1.0, iowait=0.0, irq=0.0, softirq=0.0, steal=0.0, guest=0.0, guest_nice=0.0)