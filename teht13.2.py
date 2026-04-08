from flask import Flask, jsonify
import mysql.connector

app = Flask(name)

def get_airport(icao):
    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        database="flight_game",
        user="root",
        password="YOUR_PASSWORD"
    )

    cursor = conn.cursor()
    sql = "SELECT name, municipality FROM airport WHERE ident=%s"
    cursor.execute(sql, (icao,))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result

@app.route('/kentta/<icao>')
def kentta(icao):
    result = get_airport(icao)

    if result:
        return jsonify({
            "ICAO": icao,
            "Name": result[0],
            "Municipality": result[1]
        })
    else:
        return jsonify({
            "error": "Airport not found"
        }), 404

if name == 'main':
    app.run(port=3000)