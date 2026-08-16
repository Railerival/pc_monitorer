import psutil
import miscs

def return_temp(name):
    temp_data = psutil.sensors_temperatures()
    component_list = temp_data[name]
    first_component = component_list[0]
    return int(first_component.current)

 
acpitz_temp = return_temp("acpitz") #✅
acpitz_percent = miscs.to_percent(acpitz_temp, 70) #✅
nvme_temp = return_temp("nvme") #✅
nvme_percent = miscs.to_percent(nvme_temp, 70) #✅
gpu_temp = return_temp("amdgpu") #✅
gpu_percent = miscs.to_percent(gpu_temp, 70) #✅
k10temp = return_temp("k10temp") #✅ 
k10temp_percent = miscs.to_percent(k10temp, 70) #✅

if __name__ == "__main__":
    print(acpitz_temp)
    print(nvme_temp)
    print(gpu_temp)
    print(k10temp)

print()