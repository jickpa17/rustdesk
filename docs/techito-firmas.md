# Firma y distribución de TECHITO Soporte

## Windows
La compilación piloto Windows x64 no tiene firma Authenticode. No se debe distribuir a clientes como versión oficial. La autoridad certificadora debe verificar la identidad legal del titular y emitir un certificado público de firma de código con clave protegida (hardware o servicio de firma). La firma autofirmada no resuelve el editor desconocido de SmartScreen. Microsoft Artifact Signing Public Trust no admite actualmente organizaciones colombianas: consultar la elegibilidad vigente del proveedor.

No crear ni guardar una clave privada Windows en Git, en un ZIP de artefactos, ni en registros de CI. Seleccionar el proveedor antes de automatizar la firma de producción. Para un certificado provisionado en el almacén personal de Windows mediante un proveedor compatible con SignTool:

1. Instalar SignTool del SDK de Windows y el cliente oficial del proveedor de firma.
2. Compilar el ejecutable interno; firmar los binarios propios antes de empaquetar (no reemplazar firmas de terceros).
3. Construir el lanzador final e inmediatamente firmarlo, sin modificarlo después.
4. Ejecutar el script `tools/techito-sign-windows.ps1` indicando rutas exactas de binarios propios, huella del certificado público, URL RFC 3161 del proveedor y ruta de SignTool. El script solicita a Windows/proveedor usar la clave protegida, valida identidad, sello temporal y Authenticode, y calcula SHA-256 después de firmar.
5. Probar instalación limpia, verificar editor y firma de todos los ejecutables instalados. La firma válida no elimina instantáneamente SmartScreen: la reputación se acumula. No desactivar protecciones ni pedir excepciones al cliente.

## Android
El APK piloto usa un identificador separado (`net.techito.soporte.piloto`) y firma de prueba del runner. No se distribuye públicamente ni se considera una clave definitiva. Al renovar la firma de prueba, puede requerir desinstalar el piloto antes de instalar una nueva compilación.

Antes de publicar la versión oficial, el titular debe conservar su almacén de claves privado de Android y una copia segura, separada de Git. En un equipo con JDK instalado, crear una identidad de firma propia (el comando solicita los datos y la contraseña interactivamente):

```powershell
keytool -genkeypair -v -keystore "$env:USERPROFILE\techito-android-release.p12" -storetype PKCS12 -alias techito-android -keyalg RSA -keysize 3072 -validity 10000
```

No compartir la contraseña o el almacén de claves por chat ni Git. Si se publica en Google Play, configurar Play App Signing y distinguir la clave de carga de la clave de firma de aplicaciones. Usar el mismo certificado de aplicación para futuras actualizaciones fuera de Play. La clave de producción debe custodiarse antes de habilitar un flujo de firma oficial; no reutilizar la firma del piloto.

Referencias:
- https://learn.microsoft.com/windows/apps/package-and-deploy/smartscreen-reputation
- https://learn.microsoft.com/azure/artifact-signing/quickstart
- https://developer.android.com/studio/publish/app-signing
