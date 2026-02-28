# import pandas as pd

# def allocate_round_robin(staff, service_users):
#     allocation = {}
#     for i, su in enumerate(service_users):
#         allocation[su] = staff[i % len(staff)]
#     return allocation

# staff = ["Alex", "Bola", "Chen"]
# service_users = ["AB", "AC", "AD", "AE", "AF"]

# print(allocate_round_robin(staff, service_users))
# table = allocate_round_robin(staff, service_users)

# df = pd.DataFrame(list(table.items()), columns=["Service User", "Staff"]) 
# print(df)

import csv

#read staff
with open("staff.csv", newline="") as f:
    reader = csv.DictReader(f)
    staff = [row["name"] for row in reader]

#read service users
with open("service_users.csv", newline="") as f:
    reader = csv.DictReader(f)
    service_users = [row["name"] for row in reader]

#allocation dictionary
allocation = {}

for i, su in enumerate(service_users):
    allocation[su] = staff[i % len(staff)]

#print(allocation)
#print results
# for su, staff_member in allocation.items():
#     print(f"{staff_member} is allocated to {su}")

for su, assigned_staff in allocation.items():
    print(f"{su} -> {assigned_staff}")