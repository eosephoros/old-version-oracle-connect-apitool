import oracledb
import os
import logging
from flask import Blueprint, request, jsonify, current_app
import traceback

oracledb.init_oracle_client(lib_dir="/opt/oracle/instantclient_23_9")

# 创建蓝图
blueprint = Blueprint('oracleQueryController', __name__, url_prefix='/api')

def get_oracle_connection():
    """
    建立Oracle数据库连接
    """
    try:
        # 从环境变量获取数据库配置
        host = os.getenv('ORACLE_HOST', 'localhost')
        port = os.getenv('ORACLE_PORT', 1521)
        service_name = os.getenv('ORACLE_SERVICE_NAME', 'XE')
        username = os.getenv('ORACLE_USERNAME', 'system')
        password = os.getenv('ORACLE_PASSWORD', 'oracle')
        
        # 建立连接
        connection = oracledb.connect(
            user=username,
            password=password,
            host=host,
            port=port,
            service_name=service_name
        )
        return connection
    except Exception as e:
        logging.error(f"数据库连接失败: {str(e)}")
        raise e

@blueprint.route('/oracle_query', methods=['POST'])
def oracle_query():
    """
    执行用户提供的SQL查询语句并返回结果
    """
    try:
        # 获取请求数据
        request_data = request.get_json()
        
        # 检查请求数据是否包含SQL查询语句
        if not request_data or 'sql' not in request_data:
            return jsonify({'message': '缺少SQL查询语句'}), 400
        
        sql_query = request_data['sql']
        
        # 记录查询语句（用于调试）
        current_app.logger.info(f"执行SQL查询: {sql_query}")
        
        # 获取数据库连接
        connection = get_oracle_connection()
        
        # 执行查询
        cursor = connection.cursor()
        cursor.execute(sql_query)
        
        # 获取列名
        columns = [desc[0] for desc in cursor.description]
        
        # 获取查询结果
        rows = cursor.fetchall()
        
        # 将结果转换为字典列表
        result = []
        for row in rows:
            result.append(dict(zip(columns, row)))
        
        # 关闭连接
        cursor.close()
        connection.close()
        
        # 返回结果
        return jsonify({
            'message': '查询成功',
            'data': result,
            'count': len(result)
        }), 200
        
    except oracledb.Error as e:
        error_msg = f"数据库查询错误: {str(e)}"
        current_app.logger.error(error_msg)
        current_app.logger.error(traceback.format_exc())
        return jsonify({'message': '数据库查询错误', 'error': str(e)}), 500
        
    except Exception as e:
        error_msg = f"查询处理错误: {str(e)}"
        current_app.logger.error(error_msg)
        current_app.logger.error(traceback.format_exc())
        return jsonify({'message': '查询处理错误', 'error': str(e)}), 500
