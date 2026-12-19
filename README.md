# CLAXUS — Cross-platform Media Downloader

CLAXUS is a responsive media-downloader app with a local desktop download engine, a Chromium browser extension, and build scaffolding for desktop and mobile. Brand identity: the supplied CLAXUS wordmark, black/white surfaces, neon-lime accent.

## What is implemented

- Responsive web app / installable PWA interface.
- Local Python API and download manager with queued background jobs, progress, and a persistent local downloads folder.
- Direct media-file downloads (MP4, WebM, MOV, MP3, JPG, PNG, WebP, GIF, audio and common files).
- Optional `yt-dlp` extractor for supported public media pages across its supported site list. Compatibility depends on the source site's current technical behavior and terms.
- Quality selection (best available, up to 1080p, 720p or 480p where the extractor exposes those formats).
- Local download library and Chromium extension for direct media links discovered on a page / context-menu saving.
- Windows and macOS/Linux launch scripts.
- Electron desktop wrapper source and Capacitor Android/iOS wrapper configuration.

## Start on Windows

1. Install Python 3.10+.
2. Double-click `START-CLAXUS-WINDOWS.bat`.
3. The script creates a virtual environment, installs requirements, starts the combined CLAXUS web/API service and opens `http://localhost:8080`.

## Start on macOS / Linux

1. Install Python 3.10+.
2. In Terminal, run `./START-CLAXUS-MAC-LINUX.sh` from this folder.
3. It installs requirements in `.venv`, starts the engine and opens `http://localhost:8080`.

Downloads are stored in `downloads/` on desktop. The extractor is installed from the `yt-dlp` project. Keep it updated with `python -m pip install -U yt-dlp` inside the virtual environment.

## Browser extension (Chrome / Edge / Chromium)

1. Open `chrome://extensions` or `edge://extensions`.
2. Enable Developer mode.
3. Select **Load unpacked** and choose `browser-extension/`.
4. Use it on pages that expose direct media URLs, or right-click a direct image/video/link and choose a CLAXUS save action.

The extension saves direct media URLs through the browser's download manager. It does not extract media from protected or private social posts.

## Desktop packaging source

The Electron shell is in `desktop/`.

```bash
cd desktop
npm install
npm start
npm run dist
```

Builds should be produced on the target operating system for best results. Python 3.10+ must be available to the desktop app unless the Python runtime is bundled by the release engineer. Code signing/notarization is required for trusted public distribution on Windows/macOS.

## Android / iOS source wrapper

The app is prepared for Capacitor in `capacitor.config.json` and `mobile/README.md`. Native projects are generated with Capacitor CLI. Store distribution still requires a hosted HTTPS API, native share-sheet/file-save integration, Android Studio/SDK, Xcode (macOS for iOS), developer accounts, signing and store review. The desktop loopback Python engine is not a mobile backend.

## Supported sources and limitations

The optional extractor supports a large, changing set of public media websites. No downloader can guarantee every URL. A site's login wall, private account, geo restrictions, age gate, rate limit, anti-bot system, changed page structure, or terms may prevent downloading. CLAXUS intentionally does not load browser cookies, store passwords, bypass DRM, defeat paywalls, evade authentication, or circumvent access controls. Some platforms require using their official save/export feature and may prohibit third-party downloads. Download only content you own or are authorized to save.

For a source not supported by the extractor, use the platform's official export/download feature or a direct media URL you are authorized to use.

## Security and privacy

- Local API binds to `127.0.0.1` only.
- The API validates public HTTP/HTTPS URLs and blocks private, loopback and reserved IP destinations before a download is queued.
- Download size is limited to 1 GB per item.
- No user account, cloud storage, analytics or tracking is included in this source build.
- The downloader does not use saved browser credentials or cookies.

## Release status — 2.0 source build

This is a usable desktop/local web application source release, not a hosted SaaS service and not signed native installers. The browser/PWA interface runs on mobile browsers, but mobile social-media downloading requires a deployed API and native share/save integrations before an app-store-ready Android/iOS release can be shipped. Store publishing and code signing require developer-owned accounts and credentials.


## Web deployment
See `WEB-DEPLOYMENT.md` for the hosted HTTPS deployment guide. The same-origin `web.py` entrypoint serves both the frontend and download API.
