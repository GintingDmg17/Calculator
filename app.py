from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
@app.route('/',methods=['GET','POST'])
def home():
    return render_template('tambah.html')

# Route untuk penjumlahan
@app.route('/tambah', methods=['POST', 'GET'])
def tambah():
    if request.method == 'POST':
        data = request.json
        num1 = data['num1']
        num2 = data['num2']
        result = int(num1) + int(num2)
        print(result)
        return jsonify({'result': result})
    else:
        return render_template('tambah.html')

# Route untuk pengurangan
@app.route('/kurang', methods=['POST', 'GET'])
def kurang():
    if request.method == 'POST':
        data = request.json
        num1 = data['num1'] 
        num2 = data['num2']
        result = int(num1) - int(num2)
        print(result)
        return jsonify({'result': result})
    else:
        return render_template('kurang.html')

# Route untuk perkalian
@app.route('/perkalian', methods=['POST', 'GET'])
def perkalian():
    if request.method == 'POST':
        data = request.json
        num1 = data['num1']
        num2 = data['num2']
        result = int(num1) * int(num2)
        return jsonify({'result': result})
    else:
        return render_template('perkalian.html')

# Route untuk pembagian
@app.route('/pembagian', methods=['POST', 'GET'])
def pembagian():
    if request.method == 'POST':
        data = request.json
        num1 = data['num1']
        num2 = data['num2']
        result = int(num1) / int(num2)
        return jsonify({'result': result})
    else:
        return render_template('pembagian.html')
    
@app.route('/thanks')
def thanks():
    return render_template('thanks.html')


if __name__ == '__main__':
    app.run("0.0.0.0", port=5000, debug=True)
