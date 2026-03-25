# 🧪 Guia de Teste - API Sellers (Postman)

## ✅ Pré-requisitos
- venv ativado
- `python run.py` rodando em http://127.0.0.1:5000
- Postman aberto

---

## 📋 Fluxo de Teste Completo

### 1️⃣ CRIAR SELLER (Cadastro)

**Método:** `POST`  
**URL:** `http://127.0.0.1:5000/api/sellers`  

**Body (JSON):**
```json
{
  "name": "Mini Mercado X",
  "cnpj": "12345678000100",
  "email": "mercado@test.com",
  "celular": "+5511999999999",
  "password": "senha123"
}
```

**Esperado:** `201 CREATED`  
**Resposta inclui:**
```json
{
  "mensagem": "Usuário criado. Código enviado via WhatsApp.",
  "usuario": {...},
  "_debug_codigo_para_ativacao": "1234"  ← SALVE ESTE CÓDIGO
}
```

**⚠️ Nota:** Twilio pode não enviar SMS em trial mode. Use o `_debug_codigo_para_ativacao` da resposta.

---

### 2️⃣ ATIVAR SELLER (Código de verificação)

**Método:** `POST`  
**URL:** `http://127.0.0.1:5000/api/sellers/activate`  

**Body (JSON):**
```json
{
  "celular": "+5511999999999",
  "codigo": "1234"
}
```
*(Use o código do passo 1)*

**Esperado:** `200 OK`  
**Resposta:**
```json
{
  "mensagem": "Usuário ativado com sucesso"
}
```

---

### 3️⃣ FAZER LOGIN (JWT Token)

**Método:** `POST`  
**URL:** `http://127.0.0.1:5000/api/auth/login`  

**Body (JSON):**
```json
{
  "email": "mercado@test.com",
  "senha": "senha123"
}
```

**Esperado:** `200 OK`  
**Resposta:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**✅ SALVE O `access_token` → será usado em próximos passos**

---

### 4️⃣ CRIAR PRODUTO

**Método:** `POST`  
**URL:** `http://127.0.0.1:5000/api/products`  

**Headers:**
```
Authorization: Bearer <access_token_do_passo_3>
Content-Type: application/json
```

**Body (JSON):**
```json
{
  "nome": "Arroz Integral",
  "preco": 15.50,
  "quantidade": 100,
  "status": "ATIVO",
  "imagem": "https://example.com/arroz.jpg"
}
```

**Esperado:** `201 CREATED`  
**Resposta:**
```json
{
  "message": "Produto criado com sucesso",
  "product": {
    "id": 1,
    "nome": "Arroz Integral",
    "preco": 15.5,
    "quantidade": 100,
    "status": "ATIVO",
    "imagem": "..."
  }
}
```

**✅ SALVE O `product.id` → será usado para criar venda**

---

### 5️⃣ LISTAR PRODUTOS

**Método:** `GET`  
**URL:** `http://127.0.0.1:5000/api/products`  

**Headers:**
```
Authorization: Bearer <access_token>
```

**Esperado:** `200 OK`  
**Resposta:**
```json
{
  "produtos": [
    {
      "id": 1,
      "nome": "Arroz Integral",
      "preco": 15.5,
      "quantidade": 100,
      "status": "ATIVO",
      "imagem": "..."
    }
  ]
}
```

---

### 6️⃣ CRIAR VENDA (Sale)

**Método:** `POST`  
**URL:** `http://127.0.0.1:5000/api/sales`  

**Headers:**
```
Authorization: Bearer <access_token>
```

**Body (JSON):**
```json
{
  "produtoId": 1,
  "quantidade": 5
}
```
*(Use o `product.id` do passo 4)*

**Esperado:** `201 CREATED`  
**Resposta:**
```json
{
  "message": "Venda criada com sucesso",
  "sale": {
    "id": 1,
    "user_id": 1,
    "produto_id": 1,
    "quantidade": 5,
    "preco_venda": 15.5
  }
}
```

---

### 7️⃣ LISTAR VENDAS

**Método:** `GET`  
**URL:** `http://127.0.0.1:5000/api/sales`  

**Headers:**
```
Authorization: Bearer <access_token>
```

**Esperado:** `200 OK`

---

## 🔧 DEBUG - Recuperar código por email

Se precisar recuperar o código depois:

**Método:** `GET`  
**URL:** `http://127.0.0.1:5000/api/debug/codigo/mercado@test.com`  

**Resposta:**
```json
{
  "email": "mercado@test.com",
  "codigo": "1234",
  "status": "ATIVO"
}
```

---

## ⚠️ Erros comuns

| Erro | Causa | Solução |
|------|-------|---------|
| `401 UNAUTHORIZED` no `/api/products` | Token ausente/inválido | Adicione `Authorization: Bearer <token>` no header |
| `400` no `/api/auth/login` | Email/senha incorretos | Confirme email e senha |
| `401` no `/api/auth/login` | Seller inativo | Execute `/api/sellers/activate` com código correto |
| `400` no `/api/sales` | Estoque insuficiente | Reduza quantidade ou crie mais produtos |

---

## 📊 Fluxo visual

```
1. Criar Seller
   ↓ (recebe código)
2. Ativar Seller
   ↓
3. Login
   ↓ (recebe token JWT)
4. Criar Produto
   ↓
5. Listar Produtos
   ↓
6. Criar Venda
   ↓
7. Listar Vendas
```

---

**Pronto! Teste cada endpoint na ordem acima. Qualquer erro, compartilhe o status code + mensagem de erro.**
