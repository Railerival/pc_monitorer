import psutil

swap = psutil.swap_memory() #✅
swap_total = swap.total #✅
swap_used = swap.used #✅
swap_free = swap.free #✅
swap_percent = swap.percent #✅