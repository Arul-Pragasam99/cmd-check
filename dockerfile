FROM python:3.10

WORKDIR /core

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

ENV PORT=8000

ENTRYPOINT ["uvicorn"]

CMD ["uvicorn", "main:alpha_app", "--host", "0.0.0.0", "--port", "8000"]