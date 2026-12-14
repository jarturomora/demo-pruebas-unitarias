# Demo de pruebas unitarias: Gastos de envío con pytest

Este repositorio es una demostración docente para estudiantes que empiezan a escribir pruebas unitarias en Python con `pytest` (Python 3.12) y a automatizarlas con GitHub Actions.

## Regla de negocio

Una tienda en línea calcula los gastos de envío a partir del subtotal de los productos (en euros):

- Si el subtotal es positivo y menor que 50 €, el envío cuesta **5 €**.
- Desde **50 €** inclusive, el envío es gratis (**0 €**).
- Un subtotal de cero o negativo provoca una excepción `ValueError`.

La función `gastos_envio(subtotal)` en [`envio.py`](envio.py) recibe y devuelve importes en euros y calcula únicamente la tarifa de envío.

### Casos de prueba (valores frontera e inválidos)

| Subtotal en euros | Resultado esperado | Prueba en `tests/test_envio.py` |
| ---: | --- | --- |
| 49,99 € | 5 € de envío | `test_por_debajo_de_50` |
| 50 € | 0 € de envío | `test_en_50` |
| 50,01 € | 0 € de envío | `test_por_encima_de_50` |
| 0 € | `ValueError` | `test_subtotal_invalido` |
| −1 € | `ValueError` | `test_subtotal_invalido` |

## Cómo ejecutar las pruebas localmente

Desde la raíz del repositorio, crea y activa un entorno virtual con Python 3.12:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Con el entorno virtual activo, instala `pytest` y ejecuta las pruebas:

```bash
python -m pip install pytest
python -m pytest -q
```

## Ejecución automática en GitHub Actions

El flujo definido en [`.github/workflows/pruebas.yml`](.github/workflows/pruebas.yml) ejecuta `pytest` automáticamente en cada `push` y `pull_request` sobre Python 3.12.

Para revisar el resultado y el registro de ejecución en GitHub, sigue esta ruta:

**Actions → Pruebas unitarias → pruebas → Ejecutar pruebas**

## Secuencia de la demostración en clase

Para mostrar cómo una prueba unitaria detecta un error de frontera (*off-by-one*):

1. En [`envio.py`](envio.py), cambia temporalmente `if subtotal >= 50:` por `if subtotal > 50:`.
2. Ejecuta de nuevo las pruebas:
   ```bash
   python -m pytest -q
   ```
3. Observa el único fallo en `test_en_50` (la prueba espera `0` y la función devuelve `5`).
4. Restaura `if subtotal >= 50:` y vuelve a ejecutar `python -m pytest -q` para confirmar que las 4 pruebas vuelven a pasar.
