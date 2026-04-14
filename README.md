# 🍗 Pipe Broaster — Sistema de Control de Inventario (MVP)

Sistema automatizado de control de inventario para el restaurante Pipe Broaster.
Desarrollado como MVP para la asignatura **Gerencia de Operaciones de TI** — Universidad de La Sabana.

---

## 🚀 Cómo correr el sistema

### 1. Requisitos previos
- Python 3.9 o superior instalado
- pip disponible en tu terminal

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Correr la aplicación

```bash
streamlit run app.py
```

Se abrirá automáticamente en tu navegador en `http://localhost:8501`

---

## 📁 Estructura del proyecto

```
pipe_broaster/
│
├── app.py                  # Aplicación principal (Streamlit)
├── requirements.txt        # Dependencias Python
├── README.md               # Este archivo
│
├── src/
│   └── inventario.py       # Lógica de negocio: recetas, inventario, cálculos
│
└── data/
    └── ventas_ejemplo.csv  # CSV de ejemplo para probar el sistema
```

---

## 📋 Formato del CSV de ventas

El sistema espera un archivo CSV con exactamente estas columnas:

```csv
fecha,plato,cantidad
2026-04-12,POLLO BROASTER,5
2026-04-12,CUARTO POLLO BROASTER,8
2026-04-12,ARROZ PAISA,3
```

- **fecha**: Fecha de las ventas (YYYY-MM-DD)
- **plato**: Nombre exacto del plato (ver lista en `src/inventario.py`)
- **cantidad**: Número de unidades vendidas

---

## ⚙️ Funcionalidades del MVP

| Funcionalidad | Estado |
|---|---|
| Carga de CSV de ventas | ✅ Implementado |
| Descuento automático de insumos | ✅ Implementado |
| Alertas de stock bajo | ✅ Implementado |
| Filtro y búsqueda de inventario | ✅ Implementado |
| Exportar inventario actualizado | ✅ Implementado |
| Historial de sesión | ✅ Implementado |
| Reset de inventario | ✅ Implementado |

---

## 🔧 Cómo personalizar

### Cambiar niveles mínimos de stock
Editar el diccionario `INVENTARIO_INICIAL` en `src/inventario.py`:
```python
"pollo_entero": {"nombre": "Pollo Entero", "cantidad": 30, "unidad": "unid", "minimo": 10},
```
- `cantidad`: stock actual al inicio del día
- `minimo`: nivel mínimo antes de generar alerta

### Agregar nuevas recetas
Editar el diccionario `RECETAS` en `src/inventario.py`:
```python
"NOMBRE DEL PLATO": {
    "insumo_clave": cantidad_por_unidad,
},
```

---

## 👥 Equipo
- Samuel Esteban López Huertas
- Alejandro Gómez Fierro
- Julián Andrés Barragán Pérez

**Profesor:** Mateo Andrés Barón Rojas  
**Curso:** Gerencia de Operaciones de TI — Universidad de La Sabana, 2026
