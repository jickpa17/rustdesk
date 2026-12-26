# TECHITO Soporte Remoto — piloto V1.0

Estado: **candidato sin firmar, no distribuir a clientes hasta completar las pruebas**.

Origen: RustDesk OSS 1.5.4, commit `244a2dc3e66453747902824b618f5a73dfd17d80`.
Submódulo hbb_common: `4aa4ed26519b15ede45ca3fa5b955c687b4cd3ae`.
Licencia del código derivado: AGPL-3.0 (véase LICENCE/LICENSE del origen).
Conservar avisos de autoría, licencia y enlace a código fuente correspondiente al binario distribuido. TECHITO no es una edición oficial de RustDesk.

## Alcance
- Solo Windows x64 como primer objetivo. Otros sistemas mantienen la lógica original.
- Nombre de aplicación TECHITO; interfaz inicial de asistencia entrante con marca tipográfica y español por defecto.
- Servidor de ID remoto.techito.net:21116 y relay remoto.techito.net:21117.
- La clave incluida es **pública**; nunca incluir la clave privada del servidor, tokens, contraseñas o datos de clientes.
- Perfil de recepción entrante y aprobación mediante clic; se excluye la contraseña permanente del perfil. Se mantienen los diálogos originales de autorización, fin de sesión y permisos. La contraseña temporal puede no mostrarse cuando se exige aprobación manual.
- El perfil Windows se aplica antes de la inicialización y usa el espacio de configuración de TECHITO. No modifica el verificador de firmas de la configuración externa de RustDesk.
- No se configura instalación silenciosa ni acceso desatendido. No se modifica Oracle, Coolify, Dolibarr ni el backend de TECHITO.

## Compilación
Workflow `.github/workflows/techito-windows.yml`: adaptado del workflow oficial de 1.5.4, Windows x64; las comprobaciones de integridad de dependencias del upstream se mantienen.
Se ejecutan los tests Rust y de clipboard; se sube un artefacto temporal llamado `TECHITO-Soporte-Windows-x64-piloto` con el ejecutable, hash SHA-256 y aviso de piloto.
No crea Release ni firma digital. Para distribuir es necesario revisar la licencia, vulnerabilidades, firma y nombres/metadatos de todo el paquete (incluidos componentes originales), y enlazar los fuentes exactos.

## Aceptación manual antes de publicar
1. Equipo Windows limpio y sin servicio RustDesk instalado: ejecutar el artefacto como usuario normal, sin editar el nombre de archivo ni configurar red.
2. Confirmar conexión al servidor propio (configuración y registro del servidor); verificar que un fallo del servidor o clave incorrecta no utiliza un servidor público.
3. Desde un segundo equipo en otra red, realizar una solicitud de conexión; rechazar y confirmar que no se accede; aceptar y comprobar teclado, ratón y desconexión.
4. Intentar conexión sin aprobación, contraseña permanente, acceso directo por IP y acceso tras cierre; ninguno debe permitir sesión no autorizada.
5. Verificar con instalación RustDesk previa y sin ella; no interferir con su servicio ni configuración.
6. Probar DPI y resolución pequeña, idioma, cierre y textos visibles. Probar transferencia de archivos solo con permiso.
7. Revisar latencia directa/relay, bloqueo UDP, uso de CPU/RAM y red en Oracle; confirmar TECHITO y Dolibarr operativos.
8. Comprobar integridad del archivo y comportamiento de SmartScreen; no pedir al cliente que desactive antivirus o protección.
9. Confirmar marca gráfica definitiva; el piloto usa texto TECHITO, no aún el logo corporativo.
10. Solo después de la aprobación humana, publicar un Release con licencia, fuentes verificables, hash, información de firma y enlace de descarga en la web.

No se ha probado todavía el ejecutable en un equipo físico ni se ha autorizado su uso comercial.
