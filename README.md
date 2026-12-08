# OrsayTube

[Türkçe](docs/tr/README.md)

OrsayTube plays YouTube on a Samsung Orsay TV, an Android TV device, or a TV browser. The Android phone app runs the server, and the TV connects to it over your home network.

## Download

Get the files from the [latest release](../../releases/latest).

| File | Use |
| --- | --- |
| Mobile APK | Runs the server on an Android phone |
| Android TV APK | Connects your Android TV or Google TV to the phone |
| Samsung Orsay setup ZIP | Installs the widget through Smart Hub's `develop` account |
| Full package ZIP | Contains the APKs, widget setup, source, and documentation |

## Get started

1. Install the mobile APK and open OrsayTube. Put the phone and TV on the same network.
2. On Android TV, install the TV APK and open it. Enter the phone's server address manually if discovery fails.
3. In a TV browser, open the address shown on the phone, for example `http://192.168.1.5:8080`.
4. For the Samsung Orsay widget, follow the Smart Hub setup in the [installation guide](INSTALL.md).

v4.7 brings the A.U yellow and navy theme to the phone app, Android TV launcher and Samsung Orsay widget. The mobile APK uses the same package ID and signing key as v4.6, so you can install it over your existing app.

## How it works

The phone handles search and stream resolution using NewPipe Extractor. The TV connects to the phone's local server. The TV player prefers MP4 and can offer up to 720p when a suitable stream is available. Its interface supports remote-control navigation on older TV browsers.

## Source and builds

- [mobile/](mobile/) contains the Android phone app, web interface, bundled TV APK and widget, and Java dependencies.
- [samsung-widget/](samsung-widget/) contains the Samsung Orsay widget source.
- [extractor-patch/](extractor-patch/) documents the changes to the bundled extractor.
- [scripts/](scripts/) contains the build scripts.

The mobile build uses JDK 21, Android build tools 34 or newer, Android platform 33, and R8. Set `SDK`, `JDK`, and `R8` to match the paths expected by [the build script](scripts/build_apk_orsaytube.sh), then run it from the repository. The [Android TV build script](scripts/build_apk_tv_orsaytube.sh) also needs a separate TV source tree, set through `TVAPK_SRC`. Run [the widget builder](scripts/build_widget.py) to generate the widget package and PC setup files.

The Android package ID, widget ID, and TV download paths are used by existing installations. See the [installation guide](INSTALL.md) for the TV download URL.

## Credits

The phone server and WebView architecture draw on [diekaiju/localtube](https://github.com/diekaiju/localtube). Search and stream resolution use [NewPipe Extractor](https://github.com/TeamNewPipe/NewPipeExtractor). See the [third-party notices](LICENSE-NOTICE.txt) for details.
