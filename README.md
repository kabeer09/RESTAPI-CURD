# 1.  200 OK (Success)

### Test: Get all products

```bash
curl http://127.0.0.1:5000/products
```

Expected:

```json
{
  "products": [...]
}
```

✔ Meaning: Request successful

---

# 2.  201 Created

### Test: Create product

```bash
curl -X POST http://127.0.0.1:5000/products \
-H "Content-Type: application/json" \
-d '{"id":5,"name":"Tablet","price":30000}'
```

Expected:

```json
{
  "message": "Product created",
  "data": {...}
}
```

Meaning: New resource created

---

#  3. 400 Bad Request

### Test: Send invalid JSON

```bash
curl -X POST http://127.0.0.1:5000/products \
-H "Content-Type: application/json" \
-d '{}'
```

OR missing fields:

```json
{
  "name": "Incomplete"
}
```

✔ Meaning: Client sent wrong/invalid data

---

# 4.  404 Not Found

### Test: Get non-existing product

```bash
curl http://127.0.0.1:5000/products/999
```

Expected:

```json
{
  "error": "Product not found"
}
```

Meaning: Resource doesn’t exist

---

# 5. 405 Method Not Allowed

### Test: Wrong method

```bash
curl -X POST http://127.0.0.1:5000/products/1
```

Expected:

```
405 Method Not Allowed
```

✔ Meaning: Endpoint exists, but method is wrong

---

# 6. 500 Internal Server Error

### Test: Break your code intentionally

Example mistake:

```python
return {"message", "error"}   #  set instead of dict
```

Then call any API

Meaning: Server crashed (your code issue)

---

# 7.  Duplicate ID (Custom 400)

### Test: Add same ID again

```bash
curl -X POST http://127.0.0.1:5000/products \
-H "Content-Type: application/json" \
-d '{"id":1,"name":"Duplicate","price":100}'
```

 Expected:

```json
{
  "error": "Product with this ID already exists"
}
```

✔ Meaning: Validation failed

---

#  Summary Table

| Code | Meaning            | When it happens           |
| ---- | ------------------ | ------------------------- |
| 200  | OK                 | Successful GET/PUT/DELETE |
| 201  | Created            | POST success              |
| 400  | Bad Request        | Invalid input             |
| 404  | Not Found          | Wrong ID                  |
| 405  | Method Not Allowed | Wrong HTTP method         |
| 500  | Server Error       | Code bug                  |

---

