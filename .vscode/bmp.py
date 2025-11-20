from PIL import Image
import tkinter
import tkinter.filedialog
import serial
from tkinter import ttk
from time import sleep
root = tkinter.Tk()
root.title("STEFIM")
path = None
def serialization(path):
    if not path:
        return
    r = [
    ]
    g = []
    b = []
    sendable = True
    pulses = []
    def pulse_generator(*iterators):
        print("Beginning transformation")
        pulse_list = []
        pulses.append(pulse_list)
        sb = 0
        for iterator in iterators:
            for unit in iterator:
                if sb:
                    pulse = int(unit >> 4)
                    pulses[-1][-1] = pulses[-1][-1] + pulse
                else:
                    pulses[-1].append(unit)
                sb = 1-sb
    data = Image.open(path)
    data = data.resize((16,32))
    data = data.convert("RGB")
    for y in range(data.height):
        for x in range(data.width):
            values = [value >> 4 for value in data.getpixel((x,y))]
            r.append(values[0])
            g.append(values[1])
            b.append(values[2])
    pulse_generator(r,g,b)
    info = bytearray(16*32*3)
    num_1 = d= num_2 = 0
    while num_1 < len(pulses[0]):
        for pulse in pulses:
            info[num_2] = pulse[num_1]
            num_2+=1
        num_1+=1
    try:
        cereal = serial.Serial("COM3")
    except:
        exit("Pas de connection avec un microcontrôleur")
        sendable = False
    if sendable:
        for _ in range(31):
            cereal.write(info[d:d+48])
            print("PC au Iduino")
            read(cereal,info[d:d+48])
def read(cereal,info):
    data = cereal.readall()
    if data:
        print("info envoyé:",info)
        print("data reçu:",data)
        print("Arduino au PC")
    else:
        root.after(200,read,cereal,info)
def choose_file():
    global path
    path = tkinter.filedialog.askopenfilename(
        title="Sélectionner un fichier image",
        filetypes=(
            ("Fichiers images",["*.bmp","*.png","*.jpeg","*.svg"]),
            ("Tous les fichiers","*")
                )
                )
    tkinter.Button(root,text="Débuter la tranformation",command=lambda:serialization(path)).pack()
    return path
tkinter.Label(root,text="Bienvenue au STEFIM, \n \n le Sélectionneur, \n Tranformateur et \n Envoyeur d'un \n Fichier \n Image à un \n Microcontrolleur\n").pack()
tkinter.Button(root,text="Choisir une Image",command=choose_file).pack()
root.mainloop()