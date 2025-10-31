
FROM apache/spark:latest

# Chạy với quyền root để cài đặt gói
USER root

# Tạo thư mục apt và cài đặt Python + pip
RUN mkdir -p /var/lib/apt/lists/partial && \
    apt-get update && \
    apt-get install -y python3 python3-pip && \
    pip3 install pandas sqlalchemy psycopg2-binary flask && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Đảm bảo spark-submit có trong PATH
ENV PATH="/opt/spark/bin:${PATH}"

# Copy mã nguồn vào container
COPY app.py api.py /opt/app/
WORKDIR /opt/app

# Chạy Spark job và Flask API
CMD ["bash", "-c", "spark-submit app.py && python3 api.py"]
