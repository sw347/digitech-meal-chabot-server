# 🍚 서울디지텍고 급식 알리미 (카카오톡 챗봇)

이 프로젝트는 카카오톡 챗봇을 통해 서울디지텍고등학교의 일별 급식 메뉴를 조회하는 간단한 API 서버입니다. 사용자가 "오늘 급식", "내일", "2025.10.31" 등 날짜를 포함한 메시지를 보내면, 서버가 NEIS API에서 데이터를 조회하여 카카오톡으로 응답합니다.

## 🛠️ 사용 기술 (Tech Stack)

Backend: Python 3.10, Flask

- Data API: NEIS(나이스) 교육정보 개방 포털
- Hosting: PythonAnywhere
- Chatbot: 카카오 i 오픈빌더
- Libraries: requests

## ⚙️ 아키텍처 (동작 원리)

1. 사용자가 카카오톡 채널에 "내일 급식"을 입력합니다.
2. 카카오 i 빌더가 @sys_date 엔티티를 인식하고, 설정된 '스킬'을 호출합니다.
3. '스킬'은 PythonAnywhere에 배포된 Flask 서버 (/lunch 엔드포인트)로 POST 요청을 보냅니다.
4. Flask 서버는 카카오가 보낸 JSON에서 sys_date 값을 파싱합니다.
5. 서버가 NEIS API에 YYYYMMDD 형식의 날짜로 급식 정보를 요청합니다.
6. NEIS가 급식 데이터(JSON)를 서버에 반환합니다.
7. 서버가 데이터를 가공하여 (메뉴, 칼로리, 날짜 등) 카카오톡 응답 포맷(SimpleText)으로 변환하여 반환합니다.
8. 사용자가 챗봇으로부터 급식 메뉴를 받습니다.

## 🚀 설정 및 배포 (Setup & Deploy)

### 1. Flask 서버 (PythonAnywhere)

1. PythonAnywhere에 app.py 파일을 업로드합니다.
2. Web 탭에서 'Add a new web app'을 생성하고, 'Flask'와 'Python 3.10'을 선택합니다.
3. 가상환경(Virtualenv) 설정:

- Web 탭의 'Virtualenv' 섹션에 있는 파란색 링크를 클릭하여 전용 콘솔을 엽니다.
- pip install flask requests를 실행합니다.

4. 환경 변수(Environment variables) 설정:

- Web 탭의 'Environment variables' 섹션에 NEIS API 키를 추가합니다.
- NEIS_KEY = (당신의 실제 NEIS API 키)

5. WSGI 설정:

- 'Code' 섹션의 'WSGI configuration file'을 클릭하여 편집합니다.
- from flask_app import app as application을 from app import app as application으로 수정합니다. (파일명이 app.py일 경우)

6. Reload: Web 탭 상단의 초록색 Reload 버튼을 누릅니다.

### 2. 카카오 i 오픈빌더

1. 스킬 생성:

- 스킬 메뉴 ➡️ 스킬 생성
- 이름: getLunchMenu (자유롭게)
- URL: https://(당신의 PA 도메인).pythonanywhere.com/lunch

2. 시나리오 생성:

- 시나리오 이름: 날짜별 급식 조회
- 발화 (중요):

  - 2025.10.31, 내일 급식 등 날짜 예시를 입력합니다.
  - 입력한 날짜 부분을 마우스로 드래그하여 시스템 엔티티인 @sys_date 꼬리표(태그)를 붙여줍니다.

- 파라미터: @sys_date 발화가 정상 등록되면 sys_date 파라미터가 자동으로 생성됩니다.

- 봇 답변:

  - 스킬을 선택합니다.
  - 드롭다운에서 위에서 만든 getLunchMenu 스킬을 연결합니다.

- 배포: 우측 상단의 배포 버튼을 눌러야 챗봇에 실제 반영됩니다.
