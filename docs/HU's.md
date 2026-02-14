# Historias de usuario — Picas y Filas

## HU 1 — Generar número secreto

**Como** jugador  
**Quiero** que el sistema genere un número secreto de 4 dígitos sin repetición  
**Para** poder jugar una partida.

**Criterios de aceptación:**

- El número tiene exactamente 4 dígitos.
- Los dígitos van del 0 al 9.
- No hay dígitos repetidos.

---

## HU 2 — Validar intento

**Como** jugador  
**Quiero** que el sistema valide que mi entrada sea de exactamente 4 dígitos (sin repetición)  
**Para** saber si mi intento es válido.

**Criterios de aceptación:**

- Aceptar solo entradas de exactamente 4 dígitos.
- Rechazar si la longitud es distinta de 4.
- Rechazar si hay dígitos repetidos.
- Rechazar si hay caracteres no numéricos.

---

## HU 3 — Comparar intento con secreto

**Como** jugador  
**Quiero** que el sistema me indique cuántas fijas y cuántas picas hay en mi intento  
**Para** poder deducir el número secreto.

**Criterios de aceptación:**

- **Fijas:** cantidad de dígitos correctos en la posición correcta.
- **Picas:** cantidad de dígitos que están en el número secreto pero en otra posición.
- El sistema devuelve una tupla (fijas, picas) según las reglas del juego.
