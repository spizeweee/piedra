from random import *

choose_flag= True

while choose_flag:
    jugador = input("Es tu turno, Excoge entre piedra.🪨, papel.🧻, tijera.✂️, lagarto.🦕, alien.🖖").lower().strip()

    if jugador == "piedra" or jugador == "🪨" :
        print("!escogistes piedra 🪨!")
        eleccion = "🪨"
        choose_flag = False

    elif jugador == "piedra" or jugador == "🧻" :
        print("!escogistes piedra 🧻!")
        eleccion = "🧻"
        choose_flag = False

    elif jugador == "piedra" or jugador == "✂️" :
        print("!escogistes piedra ✂️!")
        eleccion = "✂️"               
        choose_flag = False

    elif jugador == "lagarto" or jugador == "🦕" :
        print("!escogistes lagarto 🦕!")
        eleccion = "🦕"
        choose_flag = False

    elif jugador == "alien" or jugador == "🖖" :
        print("!escogistes alien 🖖!")
        eleccion = "🖖"               
        choose_flag = False        

    else:
        print("Opcion No Valida")
    eleccion_pc = choice(["🪨", "🧻", "✂️", "🦕", "🖖" ])


    print(f"Combate: {eleccion} VS {eleccion_pc}")

    if eleccion_pc == eleccion:
        print("Empate 🫠 ")



    elif eleccion_pc == "🧻" and eleccion == "🪨":
        print("💀Gana la AI 💀") 

    elif eleccion_pc == "🧻" and eleccion == "✂️":
        print("🔥Gana EL HUMANO🔥")
        
    elif eleccion_pc == "🧻" and eleccion == "🦕":
        print("🔥Gana EL HUMANO🔥")

    elif eleccion_pc == "🧻" and eleccion == "🖖":
        print("💀Gana LA AI💀")



    elif eleccion_pc == "🪨" and eleccion == "🧻":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "🪨" and eleccion == "✂️":
        print("💀Gana La AI 💀")

    elif eleccion_pc == "🪨" and eleccion == "🦕":
        print("💀Gana LA AI💀") 

    elif eleccion_pc == "🪨" and eleccion == "🖖":
        print("🔥Gana EL HUMANO🔥")



    elif eleccion_pc == "✂️" and eleccion == "🪨":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "✂️" and eleccion == "🧻":
        print("💀Gana La AI 💀")

    elif eleccion_pc == "✂️" and eleccion == "🦕":
        print("💀Gana La AI 💀") 

    elif eleccion_pc == "✂️" and eleccion == "🖖":
        print("🔥Gana EL HUMANO🔥")



    elif eleccion_pc == "🦕" and eleccion == "🪨":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "🦕" and eleccion == "🧻":
        print("💀Gana La AI 💀")

    elif eleccion_pc == "🦕" and eleccion == "✂️":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "🦕" and eleccion == "🖖":
        print("💀Gana La AI 💀")



    elif eleccion_pc == "🖖" and eleccion == "🪨":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "🖖" and eleccion == "🧻":
        print("💀Gana La AI 💀")

    elif eleccion_pc == "🖖" and eleccion == "🦕":
        print("🔥Gana EL HUMANO🔥") 

    elif eleccion_pc == "🖖" and eleccion == "✂️":
        print("💀Gana La AI 💀")                                    