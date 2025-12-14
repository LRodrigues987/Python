import os
from datetime import datetime


def criar_pasta():

    data = str(datetime.now().date())
    pasta = "download de " + data

    if not os.path.exists(pasta):
        os.makedirs(pasta)


criar_pasta() 



