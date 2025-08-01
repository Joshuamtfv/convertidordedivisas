from flask import Flask, render_template, request #Importar clases y funciones nesesarias de FLLLLASK 🌶️
import requests #para hacer solicitudes HTTP a la API de ExchangeRate-API. 💰

app = Flask(__name__) #Cree una instancia de la clase flask y se la asigne a mi variable app, el __name__ sirve paradeterminar el directorio raiz de la applicacion 


API_KEY = 'ba12ccd88a73070cffcf67c3' # Clave de la API de ExchangeRate-API  

API_URL = f'https://v6.exchangerate-api.com/v6/{API_KEY}/pair' # Construye la URL base para la API, incluyendo la clave de API y la guarda en una constante

@app.route('/', methods=['GET', 'POST']) #Define la ruta principal (/) de la aplicación y especifica que acepta solicitudes 📃

def index(): #definimos nuestra funcion index, la cual se ejecuta al entrar en la ruta principal
    
    result = None #inicializamos nuestra variable results para poder almacenar el resultado de la conversion
    if request.method == 'POST': #si nuestra peticion es una POST procedemos con el siguiente codigo
        
        # Obtener datos del formulario
        amount = float(request.form['amount']) #obtiene el monto a convertir de nuestro formulario y lo convierte a tipo float para aceptar decimales
        
        from_currency = request.form['from-currency'] #aqui obtiene la moneda de origen de nuestro formulario
        
        to_currency = request.form['to-currency'] #aqui obtiene la moneda de destino de nuestro formulario

        # Hacer la llamada a la API
        
        url = f'{API_URL}/{from_currency}/{to_currency}/{amount}' #contruimos nuestra url completa para la peticion segun los datos del formulario y las guardamos en una variable 💱(cambio de divisas xd)
        
        response = requests.get(url) # Hacemos una solicitud GET a la API y guardamos la respuesta en la variable response
        
        data = response.json() #Conviertimos la respuesta de la API a formato JSON y la almacenamos en la variable data

        if data.get('result') == 'success': #verificamos si la solicitud fur exitoSA 
            
            converted_amount = data['conversion_result'] #obtenemos el monto convertido del json de respuesta
            
            result = f"Resultado: {converted_amount:.2f} {to_currency}" #
        
        else: #si la api falla, dibujamos este mensaje en el resultado 
            result = "Error en la conversión. Intenta nuevamente."

    # Datos de ejemplo para el gráfico 
    chart_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul']
    chart_data = [20.5, 20.7, 20.9, 21.0, 21.2, 21.3, 21.5]  

    # Renderizar la plantilla con el resultado y los datos del gráfico
    return render_template('index.html', result=result, chart_labels=chart_labels, chart_data=chart_data)

if __name__ == '__main__': #Verificamos si el script se está ejecutando directamente (no importado como un módulo).

    app.run(debug=True) #: Inicia el servidor web de Flask. debug=True habilita el modo de depuración, lo que permite ver los errores en el navegador y recargar automáticamente la aplicación al guardar los cambios.