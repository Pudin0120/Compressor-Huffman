# GUÍA RÁPIDA DE INICIO

## 1️⃣ INSTALACIÓN (1 minuto)

```bash
# Navegar al proyecto
cd huffman_pro

# Ejecutar (Windows)
python main.py

# Si necesita instalar Tkinter (Linux):
# Ubuntu: sudo apt-get install python3-tk
# Fedora: sudo dnf install python3-tkinter
```

## 2️⃣ USO BÁSICO (2 minutos)

### Comprimir archivo
```
1. Abrir pestaña "Compresión"
2. Click en "📁 Cargar archivo .txt"
3. Seleccionar archivo (ej: example.txt)
4. Click en "🔨 Comprimir Archivo"
5. Verificar resultado en "Estadísticas"
```

### Descomprimir archivo
```
1. Abrir pestaña "Descompresión"
2. Click en "📁 Cargar archivo .huff"
3. Seleccionar archivo comprimido
4. Click en "🔓 Descomprimir"
5. Archivo se guarda como "*_descomprimido.txt"
```

## 3️⃣ EJECUTAR TESTS (30 segundos)

```bash
python tests/test_huffman_core.py
```

Esperado: `[OK] TODOS LOS TESTS PASARON EXITOSAMENTE`

## 4️⃣ ARCHIVOS IMPORTANTES

- `main.py` - Punto de entrada
- `README.md` - Documentación completa
- `example.txt` - Archivo de ejemplo para probar
- `requirements.txt` - Dependencias (vacío, sin requerimientos externos)

## 5️⃣ ESTRUCTURA RÁPIDA

```
domain/          ← Entidades (HuffmanNode, HuffmanTree)
core/            ← Algoritmos (Compresión, Descompresión)
infrastructure/  ← I/O (Serialización, Archivos)
visualization/   ← Visualización (Árbol)
presentation/    ← Interfaz (Tkinter)
utils/           ← Helpers (Métricas, Excepciones)
tests/           ← Pruebas
```

## 6️⃣ CARACTERÍSTICAS CLAVE

✓ Sin dependencias externas (solo Python nativo)
✓ Algoritmo Huffman optimizado O(n + k log k)
✓ Entropía de Shannon calculada
✓ Visualización del árbol
✓ Interfaz gráfica completa
✓ 100% tests pasando
✓ Arquitectura limpia

## 7️⃣ TROUBLESHOOTING

**Problema**: "No module named 'tkinter'"
**Solución**: 
- Windows: Reinstalar Python y marcar "tcl/tk"
- Linux: `sudo apt-get install python3-tk`
- Mac: `brew install python-tk`

**Problema**: La interfaz se ve rara
**Solución**: El proyecto usa ttk nativo de Tkinter, es normal en Linux

---

¡Listo! El proyecto está 100% funcional y documentado.
