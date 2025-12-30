# FastAPI Async RESTful API

Aplikasi RESTful API menggunakan FastAPI secara asynchronous / non-blocking.
Aplikasi ini dibungkus menggunakan Docker sehingga bersifat cloud native.

## Endpoint
- `/` : root endpoint
- `/async-task` : simulasi async task

## Menjalankan secara lokal
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
pip install -r requirements.txt


---


