import os

from flask import Flask,request

import Config
import oracle_query
# import missing_inspect
# from exts import db
import logging

app = Flask(__name__)
app.config.from_object(Config)  # 加载数据库配置文件
# db.init_app(app)  # 绑定到我们到应用程序
# 注册user，使用前缀 user 作为前缀访问
# app.register_blueprint(missing_inspect.blueprint)
app.register_blueprint(oracle_query.blueprint)
handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)  # 设置日志记录最低级别为DEBUG，低于DEBUG级别的日志记录会被忽略，不设置setLevel()则默认为NOTSET级别。
logging_format = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(filename)s - %(funcName)s - %(lineno)s - %(message)s')
handler.setFormatter(logging_format)
app.logger.addHandler(handler)


@app.before_request
def log_request_info():
    # 打印请求信息
    app.logger.warning(f"Request Method: {request.method}")
    app.logger.warning(f"Request URL: {request.url}")
    app.logger.warning(f"Query Params: {request.args}")
    app.logger.warning(f"Headers: {request.headers}")
    app.logger.warning(f"Remote IP: {request.remote_addr}")

    # 如果请求携带 JSON 数据，可以解析
    if request.is_json:
        print(f"JSON Data: {request.get_json()}")

'''
bash
crontab -e
# 添加：
*/15 * * * * /usr/bin/python3 /path/to/task.py
'''
def do_task():
    # 实际任务逻辑
    """
        删除files目录下除了human.svg, index.html, echarts.min.js, jquery.min.js之外的所有文件
        """
    # 定义files目录路径
    files_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'files')

    # 需要保留的文件列表
    keep_files = {'human.svg', 'index.html', 'echarts.min.js', 'jquery.min.js'}

    # 遍历目录中的所有文件
    for item in os.listdir(files_dir):
        item_path = os.path.join(files_dir, item)

        # 只处理文件，不处理目录
        if os.path.isfile(item_path):
            # 如果文件不在保留列表中，则删除
            if item not in keep_files:
                try:
                    os.remove(item_path)
                    app.logger.info(f"已删除文件: {item}")
                except Exception as e:
                    app.logger.error(f"删除文件 {item} 失败: {str(e)}")

    app.logger.info("files目录清理完成")
    return {"code":200}
@app.route('/internal/task', methods=['GET'])
def trigger_task():
    # 添加简单的认证，比如检查一个密钥（通过请求头或参数）
    # if request.headers.get('X-Auth-Token') != 'your-secret-token':
    #     return 'Unauthorized', 401
    return do_task()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8891,debug=True)