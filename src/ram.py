import psutil

ram = psutil.virtual_memory()
ram_total = ram.total
ram_available = ram.available
ram_used = ram_total - ram_available
ram_percent = ram.percent