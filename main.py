meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "ROFL": "Rolling On the Floor Laughing – ridere così tanto da rotolarsi per terra",
            "MEME": "Un'immagine, video o frase virale, spesso usata per fare satira o umorismo",
            "SIMP": "Una persona che esagera nel cercare l'attenzione di qualcuno che gli piace",
            "BOP": "Una canzone davvero bella e coinvolgente",
            "YEET": "Un'esclamazione usata quando si lancia qualcosa con forza o entusiasmo",
            "GOAT": "Greatest Of All Time – il migliore di sempre",
            "CAP": "Una bugia, qualcosa di non vero",
            "NO CAP": "La verità, nessuna bugia",
            "FOMO": "Fear Of Missing Out – la paura di perdersi qualcosa",
            "RIZZ": "Carisma o capacità di flirtare con successo"
            }
parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")
if parola in meme_dict.keys():
    print(meme_dict[parola])
else:
    print("Questa parola non è nel dizionario dei meme.")
