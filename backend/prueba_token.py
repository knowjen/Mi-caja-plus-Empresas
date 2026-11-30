
import base64

token = input("Pega el token original del login: " ).strip()

token_codificado = base64.urlsafe_b64encode(
    token.encode("utf-8")
).decode("ascii").rstrip("=")

print("\nToken para Postman:")
print("b64u." + token_codificado)
