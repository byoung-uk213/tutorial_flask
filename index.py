from flask import Flask
from flask import request
from json import loads, dumps

from pip._internal import req

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/greeting')
def handle_greeting():
    # 호출 할때 querystring 으로 target을 넘길껀데, 그 값 print 만
    if target := request.args.get('target', default=''): # 코끼리 연산자
        #get했을때 target이 있을때 아래를 실행
        print(target)
    return {"success": True, "message": "Hello, World!"}

@app.route('/user/<name>')
def handle_user_name(name):
    print(name, type(name))
    return {"success": False}

@app.route('/message', methods=['POST'])
def handle_message_post():
    print(request.data , type(request.data))
    r = loads(request.data)
    print(r["talker"], r["content"])
    return {"success": True}

@app.route('/simulate', methods=['POST'])
def handle_simulate_post():
    req = request.get_json()
    print(req, type(req))
    print(req["count"], req["objective"])
    return {"success": True, "echo" : req}


if __name__ == '__main__': # 내부 식별자 (__name__ == __main__) import를 했다면 해당 모듈이름이 나온다.
    app.run(host='0.0.0.0')




