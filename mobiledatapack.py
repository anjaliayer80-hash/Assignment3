data_pack=float(input("Enter data pack:"))
daily_use=float(input("Enter daily use:"))

pack_last=data_pack/daily_use
print ("the pack lasts:", pack_last)

data_left=data_pack%daily_use
print("the last pack:", data_left)
pack_size=(data_pack/1024)
print("pack size in GB:", pack_size)