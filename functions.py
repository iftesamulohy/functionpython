def order(item,**notes):

    print(f"order korlam {item}")
    for key , val in notes.items():
        print(f" - {key} : {val}")

order("cha",chini = "kom", zayan = 5, pudina = "dao", lebu = "olpo")

