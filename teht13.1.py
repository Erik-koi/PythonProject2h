from flask import Flask, jsonify

app = Flask(name)

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

@app.route('/alkuluku/<int:number>')
def alkuluku(number):
    return jsonify({
        "Number": number,
        "isPrime": is_prime(number)
    })

if name == 'main':
    app.run(port=3000)