from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/get_data', methods=['GET'])
def get_sim_details():
    # URL se 'num' parameter lena
    number = request.args.get('num')
    
    if not number:
        return jsonify({"error": "Please provide a number (num)"}), 400

    url = 'https://paksim.info/sim-database-online-2022-result.php'
    
    # Headers jo aapne curl me diye the
    headers = {
        'User-Agent': 'Mozilla/5.0 (Linux; Android 16; I2304 Build/BP2A.250605.031.A3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.7559.59 Mobile Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Content-Type': 'application/x-www-form-urlencoded',
        'origin': 'https://paksim.info',
        'referer': 'https://paksim.info/search-free-sim-database-online-2022.php',
        'Cookie': 'agent=923319728307; moe_c_s=1; moe_u_d=q1Yqjs_PSVGySkvMKU7VUUqJT0xJSUXml2YCeUpJScmJ5hZmFrrmxqlGuibm5pa6iUmJKbqGSQZmZiaGyYaWSSZKtQA; moe_uuid=8273b2c5-a212-4fff-b211-2cdb7e37b744; moe_s_n=RcpBDsIwDETRu3jdSGPHjdNeBSGLFCohBCzSHeLuTbrpcv68H1V_0UwcU7YCC6MKB11vKeQJS4BgRcHdysg0NFx9o5nNELOKQibu9X3UDAy0-NO3Pi_X_jxOn6CI0vzHv15b_e8'
    }

    data = {
        'cnnum': number
    }

    try:
        # POST Request bhejna
        response = requests.post(url, headers=headers, data=data)
        
        if response.status_code == 200:
            # HTML ko parse karna
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Data extract karna classes ke base par
            name = soup.find('td', class_='tg-de5r')
            cnic = soup.find('td', class_='tg-xfje')
            address = soup.find('td', class_='tg-wgsn')

            # Clean result banana
            result = {
                "status": "success",
                "data": {
                    "usage": "/get_data?num=3045611477",
                    "name": name.get_text(strip=True) if name else "Not Found",
                    "cnic": cnic.get_text(strip=True).split('(')[0].strip() if cnic else "Not Found",
                    "address": address.get_text(strip=True) if address else "Not Found",
                    "number": number,
                    "Devloper": "AD ROHIT"
                }
            }
            return jsonify(result)
        else:
            return jsonify({"status": "error", "message": "Failed to fetch data from source"}), 500

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)