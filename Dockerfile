FROM python:3.11
MAINTAINER Darshan B S "darshanbs189gmail.com"
WORKDIR /app
COPY . .
RUN python -m pip install --upgrade pip

RUN  pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
ENTRYPOINT ["python"]
CMD ["darshan.py"]
