from flask import Flask, jsonify, request
from flask_cors import CORS
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/lunch', methods=['POST'])
def get_lunch_menu():
    req_data = request.json
    
    try:
        date_str_standard = req_data['userRequest']['params']['sys_date']['value']
        dt_obj = datetime.fromisoformat(date_str_standard)
        target_date = dt_obj.strftime('%Y%m%d')

    except Exception as e:
        target_date = datetime.now().strftime('%Y%m%d')

    neis_key = os.getenv("NEIS_KEY")
    school_code = "B10"
    edu_office_code = "7010572"

    NEIS_URL = "https://open.neis.go.kr/hub/mealServiceDietInfo"
    
    params = {
        'KEY': neis_key,
        'Type': 'json',
        'ATPT_OFCDC_SC_CODE': edu_office_code,
        'SD_SCHUL_CODE': school_code,
        'MLSV_YMD': target_date
    }

    try:
        response_neis = requests.get(NEIS_URL, params=params, timeout=5)
        response_neis.raise_for_status()
        
        data = response_neis.json()
        
        try:
            menu_info = data['mealServiceDietInfo'][1]['row'][0]['DDISH_INFO']
            menu_today = menu_info.replace('<br/>', '\n')
            
        except (KeyError, IndexError):
            display_date_obj = datetime.strptime(target_date, '%Y%m%d')
            menu_today = f"{dt_obj.strftime('%Y년 %m월 %d일')}에는 급식 정보가 없습니다."

    except requests.exceptions.RequestException as e:
        menu_today = f"NEIS 서버에 접속 중 오류가 발생했습니다: {e}"
    except Exception as e:
        menu_today = f"데이터 처리 중 알 수 없는 오류가 발생했습니다: {e}"
        
    response = {
        "version": "2.0",
        "template": {
            "outputs": [
                {
                    "simpleText": {
                        "text": menu_today
                    }
                }
            ]
        }
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)