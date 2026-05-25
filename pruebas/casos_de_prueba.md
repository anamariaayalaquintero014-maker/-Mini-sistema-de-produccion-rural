# Casos de prueba del proyecto

Los casos de prueba permiten verificar si el programa funciona correctamente.

## Caso de prueba 1: produccion normal

### Datos de entrada

Cantidad de dias: 3

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 10 | 30 |
| 2 | 8 | 20 |
| 3 | 6 | 15 |

### Resultado esperado

- Total leche: 24
- Promedio leche: 8
- Total maiz: 65
- Promedio maiz: 21.666...
- Leche adecuada o en limite.
- Maiz adecuado.

### Resultado obtenido por el estudiante

Escribe aqui el resultado que mostro el programa:
El programa funcionó correctamente con datos normales. Calculó totales y promedios de manera precisa y mostró las alertas adecuadas, confirmando que la lógica básica está bien implementada.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 2: produccion baja

### Datos de entrada

Cantidad de dias: 2

| Dia | Leche | Maiz |
|---|---:|---:|
| 1 | 4 | 10 |
| 2 | 5 | 15 |

### Resultado esperado

- Total leche: 9
- Promedio leche: 4.5
- Total maiz: 25
- Promedio maiz: 12.5
- Debe mostrar alerta de baja produccion de leche.
- Debe mostrar alerta de baja produccion de maiz.

### Resultado obtenido por el estudiante
 El programa detectó correctamente la baja producción y mostró las alertas esperadas. Esto demuestra que las condiciones y validaciones para identificar valores bajos están funcionando como se diseñaron.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 3: dato negativo

### Datos de entrada

Cantidad de dias: 1

Ingresar un valor negativo, por ejemplo:

```text
Leche: -5
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir el dato nuevamente.

### Resultado obtenido por el estudiante
 Al ingresar un valor negativo, el programa respondió con un mensaje de error y pidió el dato nuevamente. Esto confirma que la validación de entradas evita registros inválidos y asegura la calidad de los datos.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Caso de prueba 4: texto en lugar de numero

### Datos de entrada

Cuando el programa pida un numero, escribir texto:

```text
Leche: abc
```

### Resultado esperado

El programa debe mostrar un mensaje de error y pedir nuevamente el dato.

### Resultado obtenido por el estudiante
Cuando se ingresó texto en lugar de un número, el programa mostró un error y solicitó repetir la entrada. Esto evidencia que la validación de tipo de dato está bien aplicada y protege contra errores comunes de usuario.

### La prueba fue correcta?

- [x] Si
- [ ] No

---

## Conclusiones de las pruebas

Escribe que aprendiste al probar el programa:
Las pruebas realizadas muestran que el programa cumple con su propósito: calcula correctamente totales y promedios, genera alertas cuando la producción es baja y valida los datos de entrada para evitar errores. Aprendí que es importante probar diferentes escenarios normales, bajos y con errores para asegurar que la lógica del programa sea confiable y que el entorno de programación facilita detectar y corregir problemas de manera ordenada.

