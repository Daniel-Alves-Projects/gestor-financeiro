from flask import Flask, render_template
# render_template: É a função responsável por buscar um arquivo HTML (dentro da pasta templates) e renderizá-lo para o usuário, permitindo injetar variáveis do Python no código HTML.

app = Flask(__name__)
# O que faz: Cria a instância da sua aplicação web.
# Detalhes: O parâmetro __name__ é uma variável especial do Python que representa o nome do módulo atual. O Flask usa isso para saber onde localizar arquivos estáticos (como CSS e imagens) e os arquivos de template (HTML) no diretório do projeto.

@app.route("/")
# O que faz: Define uma rota (URL) para a aplicação web.
#Detalhes: É um decorador do Flask. O parâmetro "/" indica a rota raiz do site (a página inicial, como http://localhost:5000/). Ele diz ao Flask: "Quando o usuário acessar a página inicial, execute a função que vem logo abaixo".


def home():
# O que faz: Define a função Python que será executada quando a rota "/" for acessada.
#Detalhes: É uma função comum do Python. Todo o código dentro dela será processado sempre que um usuário carregar a página inicial.

    mensagem = "Olá! Esta mensagem veio diretamento do python!"
    # O que faz: Cria uma variável chamada mensagem contendo uma string de texto no lado do servidor.

    return render_template("index.html", texto=mensagem)
    # O que faz: Envia a resposta HTTP de volta para o navegador do usuário.
    #Detalhes: A função render_template carrega o arquivo index.html e substitui/passa a variável mensagem para dentro do HTML sob o nome de texto. Assim, a tag {{ texto }} no HTML exibirá essa frase.
@app.route("/Sobre")
def sobre():
    return render_template("sobre.html")

if __name__ == "__main__":
# O que faz: Verifica se o arquivo script está sendo executado diretamente pelo Python.
# Detalhes: Se você rodar python app.py, a variável interna __name__ do Python assume o valor "__main__", permitindo que o bloco interno seja executado. Se o arquivo for apenas importado por outro módulo, este bloco é ignorado.

    app.run(debug=True)
    # O que faz: Inicia o servidor web de desenvolvimento do Flask.
    #Detalhes: O argumento debug=True ativa o modo de depuração. Isso faz com que o servidor reinicie automaticamente sempre que você alterar e salvar o código, além de exibir mensagens detalhadas de erro no navegador caso ocorra algum problema.