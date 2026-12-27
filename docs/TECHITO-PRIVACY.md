# Privacy notice / Aviso de privacidad

**Operator-review draft — not a finalized legal policy.** Scope: the TECHITO Soporte Windows x64 pilot and its self-hosted remote-support service. Android has a separate pilot and must be reviewed before this notice covers a public Android release. This document is a technical description and publication checklist, not a claim that every processing practice or jurisdictional obligation has been verified.

## 1. Service and consent

TECHITO Soporte is an independent AGPL-3.0 fork of RustDesk. Its purpose is remote technical assistance initiated by a customer. The Windows profile sets incoming-only connections and click approval, disables direct TCP listening, selects the TECHITO configuration namespace and does not intentionally configure unattended access. These settings are visible in the public source. Actual rejection, permission boundaries and session termination must be tested before distribution.

A user should approve only an expected session with a known technician and be free to stop the session. Screen sharing and input control can expose sensitive on-screen information. File transfer, audio, clipboard and other optional functions must only be used when appropriate and expressly authorized. Never share payment credentials, authentication codes or passwords in support sessions.

## 2. Network communication and data

The configured service uses `remoto.techito.net` (ID/rendezvous TCP/UDP port 21116 and relay TCP port 21117). Opening the client may initiate network connections to register or discover the device. The service may process remote device identifiers, IP/network connection information, connection timing and diagnostic information necessary to operate the connection. If a direct connection is unavailable, supported traffic may transit the relay. Depending on the session features and permissions, screen content, input, clipboard, audio or file data may be processed by the endpoints and transmitted as part of the session.

The upstream application includes other network-capable functionality. The pilot has not yet been fully audited for all outbound destinations, updates, diagnostics, local logs or third-party integrations. Do not interpret this notice as a promise of zero logging, zero collection, exclusive network destinations, or a definitive list of third parties. Those items must be documented after source and network verification.

## 3. Service operator and hosting

TECHITO operates a self-hosted remote support infrastructure on an Oracle Cloud server. The final notice must specify the legal controller's exact registered identity, official privacy contact, processing purposes and applicable bases, host location and relevant processors, data retention/deletion rules, any applicable transfers, and how users exercise privacy rights. The owner must verify these facts rather than infer them from the code.

The upstream source is [RustDesk](https://github.com/rustdesk/rustdesk); this notice covers the TECHITO pilot as described above, not the upstream operator's own services or policies. Review any third-party service privacy notices that apply to actual network flows before final publication.

## 4. User controls and security

- Before connecting, close private documents and other sensitive applications when practical.
- Do not accept unsolicited requests. Decline a session if the identity or purpose is unclear.
- End the connection when the requested assistance is complete; uninstall the client when no longer needed using the supported platform mechanism and documented steps.
- Do not disable security products to install the client. Review camera, microphone, screen capture and other platform permission prompts.
- Never post session identifiers, screenshots of private data or credentials in public GitHub issues.

## 5. Publication gate

Before releasing a customer binary, the operator must approve and publish the final notice, confirm the privacy contact, audit data flows and retention, display the notice at the applicable installation/consent stage, document user controls and uninstallation, and implement appropriate opt-outs for optional data transfers. The current pilot is not an approved public distribution.

The repository does not currently have GitHub Issues enabled. A dedicated private privacy contact must be confirmed before public release. Do not submit personal data in public GitHub discussions.

## Resumen en español

TECHITO Soporte permite solicitar asistencia remota y requiere autorización de conexión según el perfil de Windows. La conexión puede implicar identificadores de dispositivo, direcciones IP, registros de conexión y datos de la sesión según los permisos concedidos. El servidor de conexión está preconfigurado. No autorizamos acceso sin consentimiento ni recomendamos deshabilitar las protecciones del dispositivo.

Este aviso es un borrador técnico: falta verificar los flujos de datos, destinatarios, tiempos de conservación, mecanismos de derechos y contacto privado del responsable. Antes de distribuir el aplicativo a clientes, TECHITO deberá revisar y publicar la versión definitiva, mostrarla en el flujo de instalación o autorización y probar los controles de privacidad.
