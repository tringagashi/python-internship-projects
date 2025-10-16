
librat = ["Vdekja e bënë me koncert", "Tokë e përmbytur", "Kronikat e Narnias", "Tokë e Shëmtuar"]


te_dhenat = {
    1: {"titulli": librat[0]},
    2: {"titulli": librat[1]},
    3: {"titulli": librat[2]},
    4: {"titulli": librat[3]}
}


te_dhenat[1]["autori"] = "Robert Dalla"
te_dhenat[2]["autori"] = "Izabela Xheka"
te_dhenat[3]["autori"] = "K.S. Luis"
te_dhenat[4]["autori"] = "John Doe"

te_dhenat[1]["viti"] = 2020
te_dhenat[2]["viti"] = 2019
te_dhenat[3]["viti"] = 1950
te_dhenat[4]["viti"] = 2015


for numri, info in te_dhenat.items():
    print(f"Libri me numër {numri}: {info['titulli']}, autor {info['autori']}, botuar në vitin {info['viti']}.")


while True:
    zgjedhja = input("\nShkruani numrin e librit për të ndryshuar vitin e botimit (ose 0 për të dalë): ")
    if zgjedhja == "0":
        print("Programi u mbyll.")
        break
    if not zgjedhja.isdigit() or int(zgjedhja) not in te_dhenat:
        print("Numër i gabuar i librit.")
    else:
        zgjedhja = int(zgjedhja)
        viti_ri = input(f"Shkruani vitin e ri të botimit për librin '{te_dhenat[zgjedhja]['titulli']}': ")
        if viti_ri.isdigit():
            te_dhenat[zgjedhja]["viti"] = int(viti_ri)
            print(f"Viti i botimit të librit '{te_dhenat[zgjedhja]['titulli']}' u ndryshua me sukses.")
        else:
            print("Ju lutem jepni një vit të vlefshëm.")
