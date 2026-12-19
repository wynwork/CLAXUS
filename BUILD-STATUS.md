# CLAXUS build status

## Working in this source release
- Desktop/local web UI and local Python API.
- Direct media downloads with progress and a persistent library.
- Public media-page extraction when the optional yt-dlp dependency supports the URL and the source allows access.
- Chromium extension for direct media links.
- Installable PWA shell and mobile browser direct-link fallback.
- Electron desktop wrapper source and Capacitor mobile wrapper configuration.

## Not included as ready-to-install binaries
- No signed `.exe`, `.dmg`, `.AppImage`, `.apk`, or `.ipa` is generated in this environment.
- No hosted API is provisioned. The local Python engine binds to the same device; mobile browser direct-link fallback works, but social-page extraction from a phone needs a deployed HTTPS service.
- App-store submission, signing certificates, developer accounts, and review are outside this source package.

## Source compatibility
The optional yt-dlp engine handles only extractors currently implemented by that upstream project. A listed platform is not a guarantee that every post, image carousel, live stream, private post, or regional variant can be downloaded. CLAXUS does not bypass DRM, account login, private content, paywalls or platform access controls.
