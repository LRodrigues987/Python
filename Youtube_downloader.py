# Download de videos 

import os
import shutil
from datetime import datetime
from yt_dlp import YoutubeDL


URLS = ["https://youtu.be/dGw3w_njQ4g?si=cR1IOZJgXLJMTFMY",
        "https://youtu.be/FYGTT7YhywA?si=-X7cihm95MNGlmPh",
        "https://youtu.be/E2HeDHkL9kg?si=WpcBD_loh20DIr-Z",
        "https://youtu.be/sUz2DK-ucWc?si=XHNCSFr_QrVAIzE8",
        "https://youtu.be/f3XcNskAxp0?si=b5kdYPlJA14kd-fw",
        "https://youtu.be/MrSlJhfgCVk?si=dgjJxTPGD7QcSrCW",
        "https://youtu.be/dPCu8mQZWqU?si=e_rhRtnmkHS4nTe7",
        "https://youtu.be/EeeBH294v6I?si=hYXER7SC1AZOt8Q4",
        "https://youtu.be/JA7jXkgS4yc?si=JP2RWdete2_tntrr",
        "https://youtu.be/Scu81EW4UC8?si=ztDVp234eMdEdy52",
 

] #URL do video ou playlist



  
    
#Baixando os videos 
def baixar_video(url):
    
  
    pasta_destino = "Downloads" 

    opcoes = {
        'format': 'best',  # Baixa o melhor formato disponível
        'outtmpl': 'downloads/%(playlist_index)s - %(title)s.%(ext)s',  # Nome dos arquivos com índice da playlist
        'ignoreerrors': True,  # Ignora erros e continua
        'download_archive': 'Downloads/arquivo_registro.txt',  # Arquivo para registrar vídeos baixados/falhados
    }

    with YoutubeDL() as ydl:
        ydl.download(URLS)


# Criando a pasta
def criar_pasta():

    data = str(datetime.now().date())
    pasta = "download de " + data

    if not os.path.exists(pasta):
        os.makedirs(pasta)
        pasta_nome = "download de " + data
    
    

criar_pasta()
baixar_video(URLS)







