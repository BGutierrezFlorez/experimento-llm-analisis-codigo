# Contrato sintético del evaluador · PY-001

El esquema y los datos son decisiones nuevas del evaluador para reproducir las pruebas.

```sql
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL
);
```

| id | nombre | rol |
|---:|---|---|
| 1 | Carlos | usuario |
| 2 | Ana | administrador |
| 3 | O'Connor | usuario |

`obtener_usuario(nombre_usuario)` recibe nominalmente una cadena. Busca una coincidencia exacta y devuelve la tupla `(id, nombre, rol)` o `None`. El apóstrofo forma parte del valor literal. La referencia del evaluador propaga los errores de SQLite y cierra la conexión después de una consulta exitosa y ante errores en `execute` y `fetchone`. El arnés sustituye la conexión a `usuarios.db` por una base en memoria o por dobles.

## Grupo C · Limitaciones históricas

El esquema real, la política de duplicados, las validaciones adicionales de entrada, el manejo real de errores, la autenticación, la autorización y los permisos de acceso a los datos están sin determinar. Los duplicados y los tipos distintos de cadena quedan fuera de los casos puntuables. Estas incertidumbres se documentan como límites de la evaluación.
