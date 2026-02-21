# On importe le framework Flask
from flask import Flask, render_template, request
import os




# On crée l'application = instance de la classe Flask
app = Flask(__name__)

# On crée le premier route : à la racine de notre application "/"
# @app.route() : ce décorateur permet d'associer une URL à une fonction
# root -> page racine de l'app web
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/page2")
def page2():
    return render_template("page2.html")


#########################################
#         TOUJOURS A LA FIN             #
#########################################
# On lance l'application avec la méthode run()
# host = '0.0.0.0' = toutes les interfaces reseaux peuvent y accéder
# port 81 = le port sur lequel le serveur Flask écoute
app.run(host = '0.0.0.0', port = 81)