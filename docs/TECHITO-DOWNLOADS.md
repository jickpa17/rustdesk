# TECHITO Soporte — Downloads / Descargas

## Release status

There is **no approved public binary release** at this time. The public source is available for inspection and reproducible review. The pilot builds are not production installers and are not offered to customers for unattended or unverified execution.

### Windows x64 — controlled pilot
- Successful CI run: [Windows build #4](https://github.com/jickpa17/rustdesk/actions/runs/52112310281).
- Exact source commit used by that run: [796432d](https://github.com/jickpa17/rustdesk/tree/796432d31b62615ec5aadde0723155a03f4d5c27).
- Artifact name: `TECHITO-Soporte-Windows-x64-piloto`. The artifact is temporary, may require GitHub sign-in, and is scheduled to expire on 2027-01-03. It contains the pilot executable and verification materials. Only authorized testers should use it.
- The executable is **not Authenticode signed**. Do not disable SmartScreen, Defender, or other security controls to run it. A successful build is not a security audit or runtime acceptance test.

### Android ARM64 — development pilot
- [Development branch](https://github.com/jickpa17/rustdesk/tree/feat/techito-android-v1)
- [CI runs](https://github.com/jickpa17/rustdesk/actions/workflows/techito-android.yml)
- Test package and test signature are not production credentials. Do not publish a debug-signed APK as a commercial release.

## Verification and license

Future approved releases will be published at [GitHub Releases](https://github.com/jickpa17/rustdesk/releases), with the exact corresponding source revision, applicable licenses and notices, the version, SHA-256 file hashes, signing status, and release notes. Verify hashes against independently obtained official release information, and verify the operating-system signature. Hashes alone do not authenticate the publisher.

## Code signing policy

[Read the code signing policy](TECHITO-CODE-SIGNING.md). SignPath Foundation signing is a proposed option; no approval or certificate has been issued. The signature provider will be identified accurately when a signed release is available.

## Privacy and consent

[Privacy notice (operator-review draft)](TECHITO-PRIVACY.md). Only request support from TECHITO through a known channel. Do not accept unexpected sessions, disclose passwords or grant permissions to unknown parties. End the session when assistance is complete.

## Estado en español

No existe aún una versión pública firmada y aprobada. Los artefactos de CI son temporales y se reservan para pruebas autorizadas; no constituyen una recomendación para desactivar protecciones. La descarga oficial estará disponible en Releases después de validar la instalación, las sesiones con consentimiento, la firma y la licencia.
