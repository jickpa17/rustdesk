# Code signing policy / Política de firma de código

**Status: proposed policy for SignPath Foundation review. TECHITO has not been approved and does not currently have a SignPath Foundation certificate.** Current Windows pilot builds are unsigned. Do not claim otherwise.

## Provider and project scope

TECHITO intends to apply for [SignPath Foundation](https://signpath.org/) code signing via [SignPath.io](https://signpath.io/), subject to [the Foundation's conditions](https://signpath.org/terms). If approved, the required attribution will be displayed on the homepage and download/release pages: “Free code signing provided by SignPath.io, certificate by SignPath Foundation”. Until approval, this sentence describes the intended future attribution, not an existing service.

The scope is the TECHITO Soporte fork and the artifacts built from its corresponding public source. Paid support services are separate from the open-source client license. The upstream project is [RustDesk](https://github.com/rustdesk/rustdesk); its copyright and license are preserved. The Foundation must determine whether our fork and selected upstream base qualify.

## Roles and controls

Proposed maintainer, author, reviewer and signing approver: [jickpa17](https://github.com/jickpa17), repository owner and project maintainer. These role assignments are subject to the owner's confirmation and the provider's requirements.

- All maintainers must enable MFA for repository and signing service access before enrollment; enrollment and settings are not yet verified.
- Review all changes, including third-party changes, upstream updates and build scripts, before signing. Protect release branches and require independent review where available; any mandatory independent role must be agreed before enrollment.
- Only sign artifacts built by the authorized CI workflow from an exact reviewed commit. Require explicit human approval for each release and signing request, and verify the artifact's origin.
- Pin build actions and review dependencies. Never sign arbitrary local uploads, repurpose the certificate for other programs, or replace existing upstream signatures.
- Use provider-managed secure keys; never commit private signing keys or credentials. Follow provider technical restrictions without bypass.
- Check publisher, product name, consistent version metadata, timestamp, and signature on the final installer/executable and own installed components. Retain verification records and hashes. Sign before packaging when required and do not modify the signed final file.
- The maintainer must suspend release distribution when a compromised key, unsafe behavior, or supply-chain incident is suspected and cooperate with provider investigations.

## Downloads and privacy

- [Downloads and release verification](TECHITO-DOWNLOADS.md)
- [Privacy notice (draft)](TECHITO-PRIVACY.md)
- [Acceptance and remaining prerequisites](TECHITO-RELEASE-CHECKLIST.md)

No user should be required to disable device protections to receive technical assistance.
