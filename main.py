
# site Heroku  https://www.heroku.com/
#senha a9%NK9$hT9qfxKY


# BAIXAR o PyCharm editor ao baixar tem 30 daias gratis no PRO
#https://www.jetbrains.com/pt-br/pycharm/download/?section=windows#
#precisa para rodar criar arquivo Procfile  SEM EXTENSAO ( no diretorio tem um criado)
#conteudo com 
# worker: python main.py


#pip freeze    lista tudo que precisa para rodar
#pip freeze > requirements.txt  Gera um arquivo com lista tudo que precisa para rodar
#
#cd my-project/
#git init
#heroku git:remote -a scrip-python-24-7     ( scrip-python-24-7 nome criado no Heroku como novo APP)
#git add .   (. para adicionar todos os arquivos dentro do GIT)
git config --global user.email "m-devito@hotmail.com"
git config --global user.name "De Vito"
#git commit -am "mensagem inicial tipo DEPLOY INICIAL"
#git push heroku master   ( disponibiliza no heroku)

import requests
from datetime import datetime

requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL")

requisicao_dic = requisicao.json()
cotacao_dolar = requisicao_dic["USDBRL"]["bid"]
cotacao_euro = requisicao_dic["EURBRL"]["bid"]
cotacao_btc = requisicao_dic["BTCBRL"]["bid"]

print(f"Cotação Atualizada. {datetime.now()}\nDólar: R${cotacao_dolar}\nEuro: R${cotacao_euro}\nBTC: R${cotacao_btc}")
'''
git init
git add .
git commit -m "primeiro commit"
git branch -M main 
git remote add origin https://github.com/m-devito69/python-aulas.git
git push -u origin origin/main
'''