# Conversor de Videos 

import tkinter as tk
from tkinter import filedialog
from moviepy.editor import *

lista = []
caminhos_dos_arquivos = filedialog.askopenfilenames(
    title="Selecione os arquivos",
    filetypes=(("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*"))
)

if caminhos_dos_arquivos:
    print("Arquivos selecionados:")
    for caminho in caminhos_dos_arquivos:
        lista.append(caminho) 
else:
    print("Nenhum arquivo selecionado.")


for caminho in lista:
    video = VideoFileClip(caminho)
    video.audio.write_audiofile(caminho + ".mp3")



