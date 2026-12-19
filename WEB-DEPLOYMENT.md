# CLAXUS Web deployment

The web app and download API run on one HTTPS origin. This avoids localhost-only API calls and allows use from desktop and mobile browsers.

## Deploy on Render
1. Push this project folder to a GitHub repository you control.
2. In Render, choose **New → Blueprint**, connect the repository, and apply `render.yaml`.
3. Add a persistent disk mounted at `/app/downloads` if saved files should survive restarts/redeploys.
4. Deploy and open the HTTPS URL Render assigns to the service.
5. Copy the generated `CLAXUS_ACCESS_KEY` from the Render service environment and enter it in the app's Web Access Key field.

`CLAXUS_ACCESS_KEY` protects download/API and saved-file routes. `PORT` is supplied by the host. A hosting account and deployment authorization are required to publish a live URL; this source package is not itself a hosted website.

Only download content you own or are authorized to save. Source support depends on platform rules and technical availability. CLAXUS does not bypass DRM, private accounts, paywalls or access controls.
