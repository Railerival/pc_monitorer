import temp
import cpu
import storage
import swap
import uptime
import battery
import ram

# from pydub import AudioSegment

# from pydub.playback import play

from miscs import display_percent, bytes2human, parsed_time

print(f"""UPTIME : {parsed_time(uptime.uptime)}                                                                BATTERY : {battery.battery_percent}% ⟥
┌─────────────────────────────┐  ┌─────────────────────────────┐  ┌─────────────────────────────┐
│ 🌡  THERMALS                 │  │ 💨  FANS                    │  │ 🖥  CPU                      │
├─────────────────────────────┤  ├─────────────────────────────┤  ├─────────────────────────────┤
│ acpitz        {temp.acpitz_temp} °C  {display_percent(temp.acpitz_percent, 6)} │  │ No fan sensors              │  │ Frequency        {cpu.current_cpu_freq:.2f}MHz │
│ gpu           {temp.gpu_temp} °C  {display_percent(temp.gpu_percent, 6)} │  │                             │  │                             │
│ NVMe          {temp.nvme_temp} °C  {display_percent(temp.nvme_percent, 6)} │  │                             │  │                             │
│ k10temp       {temp.k10temp} °C  {display_percent(temp.k10temp_percent, 6)} │  │                             │  │                             │
│                             │  │                             │  │                             │
└─────────────────────────────┘  └─────────────────────────────┘  └─────────────────────────────┘

┌─────────────────────────────┐  ┌─────────────────────────────┐  ┌─────────────────────────────┐
│ 🧠  MEMORY                  │  │ 💾  SWAP                    │  │ 💾  STORAGE                 │
├─────────────────────────────┤  ├─────────────────────────────┤  ├─────────────────────────────┤
│ Percent       {swap.swap_percent}%  {display_percent(ram.ram_percent, 6)} │  │ Percent        {display_percent(swap.swap_percent, 6)}       │  │ Percent    {storage.storage_percent}%     {display_percent(storage.storage_percent, 6)} │  
│ Used          {bytes2human(ram.ram_used)}          │  │ Used           {bytes2human(swap.swap_used)}         │  │ Used       {bytes2human(storage.storage_used)}            │
│ Free          {bytes2human(ram.ram_available)}        │  │ Available      {bytes2human(swap.swap_free)}         │  │ Free       {bytes2human(storage.storage_free)}            │
│ Total         {bytes2human(ram.ram_total)}          │  │ Total          {bytes2human(swap.swap_total)}         │  │ Total      {bytes2human(storage.storage_total)}            │
│ Swap used     {bytes2human(swap.swap_used)}          │  │                             │  │                             │
└─────────────────────────────┘  └─────────────────────────────┘  └─────────────────────────────┘""")
