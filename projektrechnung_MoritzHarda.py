# Moritz Harda 1AHELS
# Projektrechnung Nr.: 13
# https://github.com/MoritzHarda/Projektrechnung

# Parallelschaltungsformeln
def par2(a,b):
    return (a*b)/(a+b)

def par3(a,b,c):
    p = par2(a,b)
    return par2(p,c)


# Serienschaltungsformel
def ser(a,b):
    return a+b


# Stromteilerformeln
def i_par2(i,a,b):
    return i * b/(a+b)


# Einheitenvorsätze
def si(x, einheit):
    vorsatz = [
        (1e3, "k"),
        (1, ""),
        (1e-3, "m"),
        (1e-6, "u"),
    ]
    
    for faktor, p in vorsatz:
        if abs(x) >= faktor:
            return f"{x/faktor:.4} {p}{einheit}"
    
    return f"{x} {einheit}"


def rechnung(uq,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,werte):

    # Gesamtwerte
    r23 = ser(r2,r3)
    r123 = par2(r23,r1)
    r1234 = ser(r123,r4)
    r12345 = par2(r1234,r5)
    r123456 = ser(r12345,r6)
    r78 = par2(r7,r8)
    r12345678 = ser(r78,r123456)

    rges = par3(r12345678,r9,r10)
    iges = uq/rges
    pges = uq * iges


    #Ströme
    i9 = uq/r9
    i10 = uq/r10

    i6 = iges - i9 - i10

    #imid (Strom im Mittelzweig)
    imid = i6

    i5 = i_par2(imid,r5,r1234)
    i4 = imid - i5

    i1 = i_par2(i4,r1,r23)

    i2 = i4 - i1
    i3 = i2

    i7 = i_par2(imid,r7,r8)
    i8 = i_par2(imid,r8,r7)


    #Spannungen
    u1 = r1*i1
    u2 = r2*i2
    u3 = r3*i3
    u4 = r4*i4
    u5 = r5*i5
    u6 = r6*i6
    u7 = r7*i7
    u8 = r8*i8
    u9 = r9*i9
    u10 = r10*i10


    #Leistungen
    p1 = u1*i1
    p2 = u2*i2
    p3 = u3*i3
    p4 = u4*i4
    p5 = u5*i5
    p6 = u6*i6
    p7 = u7*i7
    p8 = u8*i8
    p9 = u9*i9
    p10 = u10*i10

    
    #Ausgabe 
    print(f"{werte}:")
    print()
    print(f"Rges: {si(rges,'Ohm')}")
    print(f"Iges: {si(iges,'A')}")
    print(f"Pges: {si(pges,'W')}")
    print()
    print(f"R01: I1 = {si(i1,'A')}   U1 = {si(u1,'V')}   P1 = {si(p1,'W')}")
    print(f"R02: I2 = {si(i2,'A')}   U2 = {si(u2,'V')}   P2 = {si(p2,'W')}")
    print(f"R03: I3 = {si(i3,'A')}   U3 = {si(u3,'V')}   P3 = {si(p3,'W')}")
    print(f"R04: I4 = {si(i4,'A')}   U4 = {si(u4,'V')}   P4 = {si(p4,'W')}")
    print(f"R05: I5 = {si(i5,'A')}   U5 = {si(u5,'V')}   P5 = {si(p5,'W')}")
    print(f"R06: I6 = {si(i6,'A')}   U6 = {si(u6,'V')}    P6 = {si(p6,'W')}")
    print(f"R07: I7 = {si(i7,'A')}   U7 = {si(u7,'V')}    P7 = {si(p7,'W')}")
    print(f"R08: I8 = {si(i8,'A')}   U8 = {si(u8,'V')}    P8 = {si(p8,'W')}")
    print(f"R09: I9 = {si(i9,'A')}   U9 = {si(u9,'V')}      P9 = {si(p9,'W')}")
    print(f"R10: I10 = {si(i10,'A')}  U10 = {si(u10,'V')}     P10 = {si(p10,'W')}")
    print()
    print()


#Normwerte
rechnung(5,1000,1500,2200,2700,3300,5600,4700,8200,6800,10000,"Normwerte")


#Messwerte 

rechnung(5,993,1490,2183,2680,3275,5580,4671,8170,6770,9980,"Messwerte")
