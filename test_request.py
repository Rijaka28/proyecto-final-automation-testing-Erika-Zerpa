import requests
import pytest
import logging
import pathlib
from faker import Faker


# Configuracion de la URL base para las pruebas
BASE_URL = "https://jsonplaceholder.typicode.com"
fake = Faker()

# Configuracion del logging
path_dir = pathlib.Path('logs')
path_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=path_dir / 'historial.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%d-%m-%Y %H:%M:%S'
)

logger = logging.getLogger()

class TestJSONPlaceholder:
    """Tests para JSONPlaceholder API - Permite operaciones reales"""

    # TEST 1: GET - Optener tododos los posts (Exito)
    def test_get_posts_success(self):
        """GET / posts - Obtener lista de posts exitosamente"""
        logger.info("\n=== Test 1: GET posts ===")

        # Hacer peticion GET
        response = requests.get(f"{BASE_URL}/posts", timeout=10)

        # Validar codigo de estado
        assert response.status_code == 200, f"Esperado 200, obtenido {response.status_code}"
        print("✅ - Codigo de estado validado: 200 es exitoso")
        logger.info("✅ - Codigo de estado validado: 200 es exitoso")

        # Convertir a JSON
        data = response.json()

        # Validar estructura del JSON
        assert isinstance(data, list), "La respuesta deberia ser una lista"
        assert len(data) > 0, "La lista no deberia estar vacia"
        print("✅ - Estructura JSON validada: Lista de posts recibida")
        
        # Validar estructura del primer post
        first_post = data[0]
        required_fields = ["userId", "id", "title", "body"]
        for field in required_fields:
            assert field in first_post, f"Falta el campo {field} en el post"
        print("✅ - Estructura del post validada: Todos los campos requeridos presentes")

        # Validar tipos de datos
        assert isinstance(first_post["id"], int)
        assert isinstance(first_post["title"], str)
        assert isinstance(first_post["body"], str)
        print("✅ - Tipos de datos validados correctamente")

        print("🎉 Test 1 completado exitosamente!\n")

    # TEST 2: POST - Crear un nuevo post (Exito)
    def test_create_post_success(self):
        """POST / posts - Crear un nuevo post exitosamente"""
        print("\n=== Test 2: POST create post ===")

        # Datos del nuevo post
        new_post = {
            "title": fake.sentence(nb_words=6),
            "body": fake.paragraph(nb_sentences=3),
            "userId": fake.random_int(min=1, max=10)
        }
        print(f"Datos del nuevo post: {new_post}")

        # Hacer peticion POST
        response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=10)

        # Validar codigo de estado
        assert response.status_code == 201, f"Esperado 201, obtenido {response.status_code}"
        print("✅ - Codigo de estado validado: 201 es exitoso")

        # Convertir a JSON
        data = response.json()

        # Validar estructura de respuesta
        expected_fields = ["id", "title", "body", "userId"]
        for field in expected_fields:
            assert field in data, f"Falta el campo {field} en la respuesta"
        print("✅ - Estructura de respuesta validada: Todos los campos requeridos presentes")

        # Validar que el post fue creado correctamente
        assert data["title"] == new_post["title"], "El titulo no coincide"
        assert data["body"] == new_post["body"], "El cuerpo no coincide"
        assert data["userId"] == new_post["userId"], "El userId no coincide"
        assert "id" in data, "Falta el campo id en la respuesta"
        print("✅ - Nuevo post creado y validado correctamente")

        # Validar que se asigno un ID (Simulador por JSONPlaceholder)
        assert isinstance(data.get("id"), int) and data["id"] > 0, f"ID inválido en la respuesta: {data.get('id')}"
        print("✅ - ID del nuevo post validado correctamente (tipo y valor > 0)")

        print("🎉 Test 2 completado exitosamente!\n")

    # TEST 3: DELETE - Eliminar un post (Exito)
    def test_delete_post_success(self):
        """DELETE / posts/{id} - Eliminar un post exitosamente"""
        print("\n=== Test 3: DELETE post ===")

        post_id_to_delete = 1
        print(f"Intentando eliminar el post con ID: {post_id_to_delete}")

        # Hacer peticion DELETE
        response = requests.delete(f"{BASE_URL}/posts/{post_id_to_delete}", timeout=10)

        # Validar codigo de estado
        assert response.status_code == 200, f"Esperado 200, obtenido {response.status_code}"
        print("✅ - Codigo de estado validado: 200 es exitoso")

        # JSONPlaceholder devuelve un objeto vacio para DELETE exitoso
        data = response.json()
        assert data == {}, f"Esperado objeto vacio, obtenido {data}"
        print("✅ - Respuesta JSON vacia validada correctamente")

        print("🎉 Test 3 completado exitosamente!\n")