#pyhton billing listing system method 2

#Billing With GST
size = int(input("Enter Product List Size.. "))
product = []
price = []

for i in range(size):
    i = input("Enter Product Name ")
    product.append(i)

for i in range(size):
    i = int(input("Enter Price  "))
    price.append(i)

choice = input("You Want Bill With GST (Y or N)")

if choice == "Y" or choice == "y":
    gst = int(input("Enter GST Rate '%' "))
    print("=========== *BILLING* ===================")
    total = 0
    for i in range(size):
        total = total + price[i]
        print(i+1,". ",product[i]," = ",price[i],"/-")
        
    gst_amt = total * gst / 100
    final = total + gst_amt
    

    print("-----------------------------------------")            
    print("Total Pricing [Without GST] = ",total,"/-")
    print("-------------------------------------------")
    print("GST Rate '%' = ",gst)
    print("GST Amount   = ",gst_amt)
    print("-------------------------------------------")
    print("Final Pricing [with GST]   = ",final,"/-")
    print("============================================")        


else:
    print("============= *BILLING* =====================")
    total = 0
    for i in range(size):
        total = total + price[i]
        print(i+1,". ",product[i]," = ",price[i],"/-")
        
    print("---------------------------------------------")
    print("Final Pricing [Without GST] = ",total,"/-")
    print("=============================================")
