def calculate_hra(basic):
    return basic * 0.20 # 20% HRA

def calculate_net_salary(basic):
    hra = calculate_hra(basic)
    return basic + hra