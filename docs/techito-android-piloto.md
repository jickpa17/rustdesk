# TECHITO Soporte — piloto Android ARM64

Rama independiente del piloto Windows. El flujo CI usa las versiones fijadas en la compilación Android de RustDesk, con artefacto único y sin publicar releases.
- Paquete `net.techito.soporte.piloto`, separado de RustDesk y de la futura app comercial.
- Perfil compilado hacia el servidor privado mismo de TECHITO, con su clave pública, solo recepción de conexiones, aprobación por clic, sin escucha TCP directa y sin inicio al arrancar Android.
- Interfaz en español por defecto, logotipo existente, pantalla para compartir ID al entrar. Se mantienen los cuadros de autorización, permisos de captura de Android, advertencias antifraude y notificaciones. No se conceden permisos en automático.
- La firma es la de prueba del runner, no la firma comercial. No se deben dar instrucciones al cliente para desactivar Play Protect. Verificar APK, firma e integridad; probar con un equipo de laboratorio. Para versiones oficiales, aprovisionar y conservar la clave definitiva según `techito-firmas.md`.
- Pruebas reales pendientes: instalación en un Android ARM64, comprobar nombre, ID, servidor y cifrado; probar rechazo y aceptación manual, detener la conexión y confirmar que no arranca automáticamente tras reinicio. No se ha desplegado ni publicado en Play Store.

Créditos: software derivado de RustDesk, sujeto a sus licencias y avisos originales; conservar atribución y código fuente correspondiente al distribuir.
