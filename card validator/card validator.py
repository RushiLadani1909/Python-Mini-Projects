#lhun's algorithem
#5610591081018250
card = input("Enter card number:")
number = list(card)
odd_sum=0
even_sum=0
double_list=[]
# print(number)
for (idx, val) in enumerate(number):
    if(idx %2!=0):
        odd_sum=odd_sum+ int(val)
    else:    #this is even numbers
        double_list.append(int(val)*2)

double_string=""
for x in double_list:
    double_string += str(x)
# print(double_string)

double_list=list(double_string)
for x in double_list:
    even_sum=even_sum+int(x)
# print(even_sum)

total_sum=even_sum+odd_sum

# print(total_sum)
if(total_sum %10==0):
    print("valid card Number")
else:
    print("Not a valid card Number")


