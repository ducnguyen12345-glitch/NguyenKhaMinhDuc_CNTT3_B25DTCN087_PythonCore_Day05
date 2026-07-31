from fastapi import FastAPI


library =  {
"ten_thu_vien": "Thư viện Rikkei",
"dia_chi": "123 Nguyễn Văn Cừ, Hà Nội",
"gio_mo_cua": "08:00 - 21:00"
}

# BÀI 1: TẠO DỰ ÁN FASTAPI MỚI 
app = FastAPI()

@app.get('/api/v1/library-info')
def get_library():
    return library

# BÀI 2: CHẠY UVICORN & TEST SWAGGER UI 
