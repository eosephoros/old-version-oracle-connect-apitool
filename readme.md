# Oracle数据查询API接口文档

## 项目概述
这是一个基于Flask框架开发的Oracle数据库查询API服务，允许用户通过HTTP请求执行SQL查询操作。

## 技术栈
- 后端框架：Flask 3.1.2
- 数据库：Oracle
- 数据库驱动：oracledb 3.3.0
- 环境管理：python-dotenv

## 部署说明
### 环境变量配置
需要先把已经切粉了的压缩包进行合并

```shell
cat instantclient-basic-linuxx64_* > instantclient-basic-linuxx64.zip

# 切分
split -b 100m instantclient-basic-linuxx64.zip instantclient-basic-linuxx64_
```

在运行应用前，请确保设置了以下环境变量：
```bash
ORACLE_HOST=数据库主机地址 (默认: localhost)
ORACLE_PORT=数据库端口 (默认: 1521)
ORACLE_SERVICE_NAME=数据库服务名 (默认: XE)
ORACLE_USERNAME=数据库用户名 (默认: system)
ORACLE_PASSWORD=数据库密码 (默认: oracle)
```

### 运行方式
- 直接运行：`python startAPI.py`，将在0.0.0.0:8891启动服务
- 使用Docker部署：项目包含Dockerfile和docker-compose.yaml配置文件

## API接口详情

### 1. SQL查询接口

#### 接口信息
- **接口名称**：Oracle SQL查询
- **接口描述**：执行用户提交的SQL查询语句，并返回查询结果
- **请求方法**：POST
- **请求地址**：`/api/oracle_query`
- **内容类型**：application/json

#### 请求参数
| 参数名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| sql | String | 是 | 要执行的SQL查询语句 |

#### 请求示例
```json
{
  "sql": "SELECT * FROM users WHERE id > 100"
}
```

#### 响应参数
| 参数名 | 类型 | 描述 |
|--------|------|------|
| message | String | 响应消息，如"查询成功"或错误信息 |
| data | Array | 查询结果数据数组 |
| count | Integer | 查询结果条数 |

#### 成功响应示例
```json
{
  "message": "查询成功",
  "data": [
    {
      "ID": 101,
      "NAME": "张三",
      "AGE": 25
    },
    {
      "ID": 102,
      "NAME": "李四",
      "AGE": 30
    }
  ],
  "count": 2
}
```

#### 错误响应示例
```json
{
  "message": "数据库查询错误",
  "error": "ORA-00904: \"INVALID_COLUMN\": invalid identifier"
}
```

#### HTTP状态码
- **200**：查询成功
- **400**：请求参数错误（缺少SQL查询语句）
- **500**：服务器内部错误（数据库连接或查询错误）

### 2. 内部任务接口

#### 接口信息
- **接口名称**：系统清理任务
- **接口描述**：清理files目录下的临时文件，保留指定文件
- **请求方法**：GET
- **请求地址**：`/internal/task`

#### 功能说明
该接口会定期清理`files`目录下的文件，仅保留以下文件：
- human.svg
- index.html
- echarts.min.js
- jquery.min.js

其他所有文件将被删除。

## 日志记录
系统会在每个请求之前记录以下信息：
- 请求方法
- 请求URL
- 查询参数
- 请求头
- 客户端IP地址
- JSON数据（如果请求包含JSON）

## 安全注意事项
- `/api/oracle_query`接口直接执行用户提交的SQL，存在SQL注入风险，生产环境中需增加SQL验证机制
- `/internal/task`接口目前无身份验证，建议添加认证机制防止未授权访问

## 错误处理
- 数据库连接失败时返回500状态码和错误信息
- SQL语法错误或其他数据库错误返回500状态码
- 缺少必要参数时返回400状态码

## 依赖包
- Flask==3.1.2
- oracledb==3.3.0
- python-dotenv==1.1.1