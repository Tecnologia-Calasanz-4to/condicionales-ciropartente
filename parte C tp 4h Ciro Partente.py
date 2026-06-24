def sobres_que_compro(plata, precio_sobre):
    return plata // precio_sobre
def plata_sobrante(plata, precio_sobre):
    return plata % precio_sobre
def figuritas_de_sobres(plata, precio_sobre, por_sobre):
    sobres = sobres_que_compro(plata, precio_sobre)
    return * por_sobre

plata = int(input("Decime cuanta plata tenes: "))
precio_sobre = int(input("Decime el precio de cada sobre: "))
por_sobre = int(input("Decime cuantas figuritas trae cada sobre: "))

sobres = sobres_que_compro(plata, precio,sobre)
sobrante = plata_sobrante(plata, precio_sobre)
figuritas = figuritas_de_sobres(plata, precio_sobre, por sobre)

print("Sobres que podes comprar:", sobres)
print("Plata sobrante:", sobrante)
print("Figuritas obtenidas:", figuritas) 
    
 
