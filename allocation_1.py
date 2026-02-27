import pandas as pd

def allocate_round_robin(staff, service_users):
    allocation = {}
    for i, su in enumerate(service_users):
        allocation[su] = staff[i % len(staff)]
    return allocation

staff = ["Alex", "Bola", "Chen"]
service_users = ["AB", "AC", "AD", "AE", "AF"]

print(allocate_round_robin(staff, service_users))
table = allocate_round_robin(staff, service_users)

df = pd.DataFrame(list(table.items()), columns=["Service User", "Staff"]) 
print(df)