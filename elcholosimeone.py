año=int(input("Deci el año actual"))
if (año%4)==0 and (año%100)!=0 or (año%400)==0:
    print("Es año biciesto")
else:
    print("No es año biciesto")
 
