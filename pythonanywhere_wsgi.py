import sys
import os

# Adicione o diretório do seu projeto ao sys.path
# Para o seu caso: /home/Furious777/mysite
path = '/home/Furious777/mysite'
if path not in sys.path:
    sys.path.append(path)

# Mude para o diretório do projeto
os.chdir(path)

# Importe o objeto 'app' do seu arquivo app.py
from app import app as application

# O PythonAnywhere espera que o objeto se chame 'application'
