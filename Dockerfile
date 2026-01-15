# 使用官方 Python 镜像作为基础镜像
FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

## 替换系统源为阿里云
#RUN sed -i 's/http.debian.net/mirrors.aliyun.com/g' /etc/apt/sources.list && \
#    sed -i 's/https:\/\/deb.debian.org\/debian\//http:\/\/mirrors.aliyun.com\/debian\//g' /etc/apt/sources.list

## 替换系统源为阿里云
RUN sed -i 's@deb.debian.org@mirrors.aliyun.com@g' /etc/apt/sources.list.d/debian.sources


# 复制当前目录下的所有文件到容器中的 /app 目录
COPY . .

# 设置 Oracle Instant Client 环境变量
ENV LD_LIBRARY_PATH=/opt/oracle/instantclient_23_9
ENV ORACLE_HOME=/opt/oracle/instantclient_23_9
ENV TNS_ADMIN=/opt/oracle/instantclient_23_9:/network/admin

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ghostscript \
        vim \
        unzip

# 安装 Oracle Instant Client
RUN mv instantclient/ /opt/oracle/ && \
    export LD_LIBRARY_PATH=/opt/oracle/instantclient/instantclient_23_9/:$LD_LIBRARY_PATH && \
    echo '/opt/oracle/instantclient/instantclient_23_9' > /etc/ld.so.conf.d/oracle-instantclient.conf && \
    ldconfig


# 安装 Ghostscript 和 Oracle Instant Client 依赖
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libaio1 \
    rm -rf /var/lib/apt/lists/*

# 安装依赖（如果有的话）
RUN pip install --no-cache-dir -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/

# 暴露应用运行的端口
EXPOSE 8891

# 启动命令，运行 Flask 应用
CMD ["python", "startAPI.py"]
