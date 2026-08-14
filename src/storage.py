import psutil
from miscs import display_percent, bytes2human

storage = psutil.disk_usage("/home/rai") #replace with home dir

storage_total = storage.total #✅
storage_used = storage.used #✅
storage_free = storage.free #✅
storage_percent = storage.percent #✅

# print(bytes2human(storage_total))
# print(bytes2human(storage_used))
# print(bytes2human(storage_free))
# print(display_percent(storage_percent, 20))

