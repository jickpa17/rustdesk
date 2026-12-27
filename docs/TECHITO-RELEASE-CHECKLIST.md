# TECHITO Soporte — Release and SignPath readiness

This is a factual checklist, not a certification or statement of eligibility. See [SignPath Foundation conditions](https://signpath.org/terms).

## Verified repository evidence

- [x] Public GitHub fork of [RustDesk](https://github.com/rustdesk/rustdesk).
- [x] AGPL-3.0 license preserved in [LICENCE](../LICENCE).
- [x] TECHITO project homepage in its Windows development branch.
- [x] Automated Windows pilot CI with successful build [#4](https://github.com/jickpa17/rustdesk/actions/runs/52112310281) and [exact source](https://github.com/jickpa17/rustdesk/tree/796432d31b62615ec5aadde0723155a03f4d5c27).
- [x] Published project documentation describing proposed signing policy, download status, and preliminary privacy disclosures.

## Before applying to SignPath Foundation

- [ ] Confirm all components of the distributed package satisfy the provider's OSS licensing conditions (including upstream/submodule and dependencies); verify that the chosen upstream base normally publishes signed builds and is eligible.
- [ ] Confirm owner and team roles; enable/verify MFA and configure review and approval controls consistent with the provider's policy.
- [ ] Review signing requirements for binary metadata. The current Windows resource metadata still includes an upstream company name; ensure final own binaries identify the correct publisher and have consistent product name/version without removing upstream attribution.
- [ ] Verify network destinations, data processing, logs, retention, privacy contact and user controls; finalize the privacy notice and display it where required, including during installation if applicable.
- [ ] Validate fresh Windows install and portable usage, uninstall, approvals/denials, session ending, permissions, existing RustDesk installation isolation, and connectivity with the intended server. See [acceptance tests](TECHITO-SOPORTE.md).
- [ ] Identify a safe and approved means of publishing the first release in the form to be signed. The Foundation requires previously released software; do not distribute the unsigned pilot to customers to satisfy this requirement. Ask the provider whether a source release or controlled prior release suffices; obtain production-capable signing separately if needed.
- [ ] Gather honest, verifiable project-specific adoption evidence (download counts, independent reviews or community discussions). RustDesk's reputation is upstream evidence, not TECHITO's own adoption.
- [ ] Apply only after assessing the remaining requirements; approval is discretionary.

## Before distributing a signed release

- [ ] Obtain signing provider approval or a valid publicly trusted certificate; add accurate provider attribution on homepage and download pages.
- [ ] Configure traceable CI and provider-specific signing; ensure secrets and private keys never enter Git or build artifacts.
- [ ] Verify final signature, timestamp, metadata, and SHA-256, including own nested/installed binaries; review and approve each release.
- [ ] Provide exact corresponding source, license, copyright and release notes. Preserve upstream license notices.
- [ ] Verify that the final release behaves correctly with default operating-system security settings in clean and upgraded environments.
- [ ] Publish the approved release at GitHub Releases and update the download page. Do not advertise SmartScreen reputation as guaranteed by a signature.

## Application fields (draft)

- Project name: TECHITO Soporte
- Repository: https://github.com/jickpa17/rustdesk
- Homepage: https://github.com/jickpa17/rustdesk/tree/feat/techito-soporte-v1
- Download page (currently documents pilot only): https://github.com/jickpa17/rustdesk/blob/feat/techito-soporte-v1/docs/TECHITO-DOWNLOADS.md
- Privacy page (draft; finalize before submission): https://github.com/jickpa17/rustdesk/blob/feat/techito-soporte-v1/docs/TECHITO-PRIVACY.md
- Build system: GitHub Actions
- Tagline: Open-source remote desktop support for secure, consent-based technical assistance.
- Reputation: new project, public source and automated pilot builds; no independent adoption evidence verified yet.

No SignPath application has been submitted by this checklist, and no signing certificate has been issued.
