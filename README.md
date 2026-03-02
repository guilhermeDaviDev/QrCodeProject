# 📌 Gerador de QR Code em Python

Este projeto gera automaticamente um **QR Code em imagem (.png)** a partir de um link ou texto usando Python.

---

## 🚀 O que esse código faz?

- Cria um QR Code a partir de um link ou qualquer texto.
- Gera a imagem automaticamente.
- Salva o arquivo como `qrcode1.png`.
- Define nível de correção de erro alto (Q).
- Permite configurar tamanho e borda.

---

## 📦 O que precisa instalar?

Você precisa ter:

- Python 3 instalado
- Biblioteca `qrcode` com suporte a imagem (Pillow)

### Instalação:

```bash
pip install qrcode[pil]
```

---

## 🧠 Onde colocar o link?

No código, altere esta linha:

```python
data = "https://github.com/guilhermeDaviDev"
```

Substitua pelo link ou texto que você quiser transformar em QR Code:

```python
data = "https://seusite.com"
```

---

## 💾 Onde o QR Code é salvo?

O arquivo é salvo automaticamente na **mesma pasta onde o script Python está**.

Nome do arquivo:

```python
img.save("qrcode1.png")
```

Se quiser mudar o nome:

```python
img.save("meu_qr.png")
```

---

## ⚙️ Configurações do QR Code

```python
qr = qrcode.QRCode(
    version=None,  # tamanho automático
    error_correction=qrcode.constants.ERROR_CORRECT_Q,  # alta correção de erro
    box_size=10,  # tamanho de cada "quadradinho"
    border=4,  # tamanho da borda
)
```

### 🔎 Explicando:

- **version=None** → tamanho automático
- **ERROR_CORRECT_Q** → permite até ~25% de erro
- **box_size=10** → aumenta/diminui o tamanho do QR
- **border=4** → espaço branco ao redor

---

## ▶️ Como executar?

No terminal, dentro da pasta do arquivo:

```bash
python nome_do_arquivo.py
```

Se tudo estiver certo, aparecerá:

```
QR Code gerado com sucesso!
```

E o arquivo `qrcode1.png` será criado.

---

## 🖼 Exemplo de uso

Você pode usar para:

- Links de portfólio
- GitHub
- Instagram
- Pagamentos PIX
- Wi-Fi
- Qualquer texto



---

## 📄 Licença

Uso livre para fins educacionais e pessoais.