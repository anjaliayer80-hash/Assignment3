
momo_price, momo_qnty = 180, 2
thakali_price, thakali_qnty = 450, 1
lassi_price, lassi_qnty = 120, 3

service_charge = 0.1
VAT = 0.13
Eachfriend = 3
money = 500

sub_total = (momo_price * momo_qnty) + (thakali_price * thakali_qnty) + (lassi_price * lassi_qnty)

service = sub_total * service_charge

vat = (sub_total + service) * VAT

grand_total = sub_total + service + vat

each_friend = grand_total / Eachfriend

needed = int(grand_total // money)
remaining = grand_total % money

print(f"Subtotal : Rs {sub_total}")
print(f"Service : Rs {service}")
print(f"VAT : Rs {vat}")
print(f"Grand total : Rs {grand_total}")
print(f"Each friend : Rs {each_friend}")
print(f"Rs {money} notes needed : {needed} | remaining Rs {remaining}")
