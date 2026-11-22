# Install OrsayTube v4.6

[Türkçe](docs/tr/INSTALL.md)

Download the APKs and setup files from the [v4.6 release](https://github.com/Emircan56/OrsayTube/releases/tag/v4.6). Connect the phone and TV to the same network.

## Android phone

Install the mobile APK and open OrsayTube. Android may ask you to allow app installs from the browser or file manager you used to open it. The APK is signed with the same key as the previous version, so an in-place update keeps your app data. v4.6 has a version code of 48.

Keep the phone server running while the TV is connected. Use the address shown in the phone app in the steps below.

## Samsung Orsay widget

### Install from a PC

1. Unzip the Samsung Orsay setup package.
2. Use the setup package's widget-list generator and serve `LOCALTUBETV.zip` and `widgetlist.xml` from your PC. A compatible widget server such as SammyGO can do this.
3. In Smart Hub, sign in with the `develop` account. Open the development menu, enter the PC's IP address as the server IP, then synchronize user applications.
4. Open OrsayTube TV and enter the phone server address, for example `192.168.1.5:8080`.

### Install from the phone

The phone server also serves the widget package and list. In Smart Hub, sign in with the `develop` account, set the server IP to the phone's IP, and synchronize user applications. If your TV only connects on port 80 and cannot reach the phone server on port 8080, use the PC method.

## TV browser

Open the phone server address in the TV's browser, for example `http://192.168.1.5:8080`. The server detects supported TV browsers and shows the remote-friendly interface.

- Press **Up** to reach the toolbar. In the player, press **Down** to reach its controls.
- Press **3** from the browsing screen for the remote-control guide.
- Press **Back** to close the player or the related videos list. On the grid, press **Back** twice to exit.

## Android TV and Google TV

Install the Android TV APK from the release page or download it in the TV browser from `http://PHONE-IP:8080/localtube-tv.apk`. Allow installs from the app opening the APK if Android prompts you.

Open OrsayTube TV. It looks for the phone server over Wi-Fi. Enter the address manually if discovery fails.

## Playback controls

| Action | Remote control |
| --- | --- |
| Search | Press **1** from the grid, or reach the toolbar with **Up** |
| Quality | Press **1** in the player, or select Quality |
| Speed | Press **2** in the player, or select Speed. The range is 0.75× to 2× |
| Related videos | Press **3** in the player, or select Related |
| Full screen | Press **4** in the player, or select Full Screen |

The TV player prefers MP4. It can offer 720p or 360p when available, with experimental HLS at the end of the quality list. On supported phones, HLS is preferred. Related videos open when playback ends.

## Troubleshooting

- Run diagnostics on the phone. Look for `source: newpipe` and an HTTP 206 response. If diagnostics report a sign-in wall, try a different Wi-Fi connection.
- The quality menu shows the streams available for the current video. Initial 720p resolution can add a few seconds. Resolved streams are cached for 30 minutes.
- Press **OK** in the TV player or use Retry to fetch a fresh stream URL. On the phone, you can also open the video in an external player such as VLC.
- If the remote's colored buttons do not work, use the directional and number buttons.

## Technical notes

The Android phone app runs a local HTTP server and WebView. NewPipe Extractor and Rhino handle stream resolution. For 720p MP4, the server checks signed WEB_EMBEDDED_PLAYER formats. Fallbacks include Innertube and Piped. The Android TV APK and Orsay widget load the TV interface from the phone. Requests to YouTube originate from the phone.

See the [third-party notices](LICENSE-NOTICE.txt) for credits.
