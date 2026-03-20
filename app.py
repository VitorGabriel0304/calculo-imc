from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'imc_secret_key_2026'


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/resultados')
def resultados():
    calculos = [
    {    
        'nome': 'Ana Paula Souza',
        'peso': 58,
        'altura': 1.65,
        'imc': round(58.0 / (1.65 ** 2), 2),
        'classificacao': 'peso normal'  
    },   
    {                              
        'nome': 'Carlos Eduardo Lima',
        'peso': 95.0,
        'altura': 1.78,
        'imc': round(98.0 / (1.78 ** 2), 2),
        'classificacao': 'sobrepeso'  
    },
    {                              
        'nome': 'Lui',
        'peso': 95.0,
        'altura': 1.78,
        'imc': round(98.0 / (1.78 ** 2), 2),
        'classificacao': 'Obesidade Grau I'  
    },
    {                              
        'nome': 'Crustacio',
        'peso': 95.0,
        'altura': 1.78,
        'imc': round(98.0 / (1.78 ** 2), 2),
        'classificacao': 'Obesidade Grau II'  
    } 

    ]
    return render_template('resultados.html', calculos=calculos, total=len(calculos))


@app.route('/calcular', methods=['GET', 'POST'])
def calcular():
    return render_template('formulario.html')


if __name__ == '__main__':
    app.run(debug=True)
