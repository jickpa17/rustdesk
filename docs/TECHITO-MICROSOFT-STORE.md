# TECHITO Soporte — piloto MSIX x64 para Microsoft Store

**No publicado, no firmado, no autorizado para distribución a clientes.** Rama
independiente de la versión EXE y de Android. No modifica el servidor privado,
Coolify, Dolibarr ni la atención por WhatsApp.

El objetivo es evaluar un Windows desktop app MSIX para asistencia iniciada y
autorizada por el cliente. La Store firma los paquetes MSIX que pasan certificación;
no firma automáticamente los EXE distribuidos por cuenta propia. No debe pedirse
a los clientes que desactiven SmartScreen, Defender o Smart App Control.

## Registro (responsable de TECHITO)

1. Acceder a https://partner.microsoft.com/dashboard con la cuenta Microsoft que
   administrará la organización y activar MFA.
2. Iniciar el registro para Windows y Xbox. Elegir Colombia y el tipo que corresponda
   a la identidad jurídica real del negocio; si es entidad legal registrada, Company.
   Usar exactamente los datos del registro empresarial, sin inventar entidad o NIT.
3. Completar la verificación de identidad/empresa y aceptar los términos personalmente.
4. Crear una app MSIX y reservar el nombre **TECHITO Soporte** (si está disponible).
5. En la identidad del producto, copiar exactamente: Package/Identity/Name,
   Package/Identity/Publisher y Package/Properties/PublisherDisplayName. No compartir
   contraseñas, códigos de autenticación, tokens ni documentos de verificación en GitHub.

Documentación oficial:
- https://learn.microsoft.com/windows/uwp/publish/account-types-locations-and-fees
- https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options
- https://learn.microsoft.com/windows/msix/desktop/desktop-to-uwp-prepare

## GitHub Actions

Workflow TECHITO Soporte - Microsoft Store MSIX piloto, en esta rama. El primer
push del workflow dispara la compilación Windows x64, conserva pruebas del
compilador y de clipboard y agrega pruebas del empaquetado. No sube Release,
no utiliza certificados ni firma, no envía nada a Microsoft.

Descargar el artefacto TECHITO-Soporte-MSIX-x64-piloto solo para pruebas. El
identificador TECHITO.Soporte.Pilot y CN=TECHITO Test Pilot son provisionales.
Cuando Partner Center facilite la identidad real, se podrá ejecutar el mismo
workflow con los tres valores exactos y versión MSIX (por ejemplo 1.5.4.0).
Si el workflow no aparece en Run workflow desde la rama por defecto, habilitar
la ejecución mediante un cambio explícito en esta rama; no fusionar en producción
solo para probar. Un paquete sin firma no es para instalación normal de clientes.

## Alcance de compatibilidad

El empaquetado parte del directorio release Flutter y usa MakeAppx, no el
EXE autoextraíble. Se excluyen los controladores externos y se rechazan archivos
de instalación y controladores en la preparación. Se conserva el perfil
TECHITO con servidor remoto.techito.net, clave pública y aprobación por clic.
El perfil de compilación piloto deshabilita el instalador tradicional y bloquea
rutas CLI de instalación/servicio, elevación y controladores; aún no constituye
una auditoría de todas las rutas de servicio o de privilegios de RustDesk.
El MSIX no declara servicios de Windows ni controladores. Esto excluye del
objetivo el control de pantallas UAC, impresión remota y funciones de controlador.
Si hay un TECHITO tradicional instalado, probar primero en una máquina limpia;
no intentar instalar o desinstalar a la fuerza. La compatibilidad con otros
clientes y servicios debe comprobarse explícitamente.

## Puertas de publicación obligatorias

- Compilación verde y MakeAppx valida manifiesto; ejecutar Windows App Certification Kit (WACK).
- Probar instalación y desinstalación en Windows 10/11 limpios mediante el mecanismo
  oficial de pruebas MSIX, usando certificado de prueba solo en VM controlada o canal
  de prueba Store cuando esté disponible. No instalar certificado de prueba en equipos de clientes.
- Verificar inicio como usuario estándar, identidad visual, presentación de ID
  y conexión al servidor privado. Probar desde otra red aceptación/rechazo,
  teclado/ratón, cierre, permisos y ausencia de acceso sin consentimiento.
- Verificar que no crea servicios, instala drivers, se autoactualiza fuera
  de Store, inicia en segundo plano sin solicitud ni interfiere con otro cliente.
- Revisar VC++ runtime, dependencias, todos los destinos de red, datos y licencia
  AGPL y avisos upstream. Revisar implicaciones de MSIX en posibles restricciones
  de configuración con otros paquetes.
- Finalizar y publicar aviso de privacidad real aprobado por TECHITO, contacto,
  responsable, tratamiento de datos y flujos verificados; ver TECHITO-PRIVACY.md.
- Preparar descripción en español, capturas reales, notas para certificación y
  justificación runFullTrust: cliente desktop de soporte remoto atendido.
  Explicar de forma transparente el tipo de acceso, consentimiento y cómo terminar sesión.
- No autorizar acceso de certificadores a cuentas o datos reales; proporcionar
  entorno de prueba separado si Microsoft lo solicita.
- Enviar a revisión manual solo después de completar pruebas y políticas oficiales.
  No hay plazo garantizado de aprobación; mantener el lanzamiento comercial
  independiente de la revisión Store.

Versión piloto sin garantía de aprobación. El paquete de producción debe usar
la identidad reservada real y conservar enlace a fuentes exactas y licencia.
