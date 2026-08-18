users = {
    "admin01": {
        "username": "admin01",
        "password": "123456",
        "role": "admin",
        "is_active": True,
    },
    "student01": {
        "username": "student01",
        "password": "123456",
        "role": "user",
        "is_active": True,
    },
    "student02": {
        "username": "student02",
        "password": "123456",
        "role": "user",
        "is_active": False,
    },
}

resources_db = [
    {
        "id": 1,
        "title": "JWT Authorization",
        "description": "Tài liệu hướng dẫn giải mã JWT",
        "url": "https://example.com/jwt.pdf",
        "is_published": True,
        "created_by": "admin01"
    },
    {
        "id": 2,
        "title": "Database Internal",
        "description": "Tài liệu nội bộ về tối ưu SQL",
        "url": "https://example.com/db.pdf",
        "is_published": False,
        "created_by": "admin01"
    }
]