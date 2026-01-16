meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL": "bir şakaya karşılık cevap",
            "SHEESH": "onaylamamak",
            "CREEPY": "korkunç",
            "AGGRO": "agresifleşmek/sinirlenmek",
            }

print("sözlük uygulamasına hoşgeldin")

for i  in range(5):
    word = input("anlamını bilmediğiniz bir kelime yazın:")
    word = word.upper()

    if word in meme_dict.keys():
        print("anlamı:", meme_dict[word])
    else:
        print("bu kelimenin anlamını bilmiyorum başka bir konuda yardımcı olabilirim")
