# NewPipe Extractor patch

The v4.3 patch catches Android client failures and tries iOS, visionOS, and web clients. If none returns streaming data, it rethrows the original error. It also makes `setStreamType` null-safe.

Compile the patched class with `javac --release 11 -cp <extractor-jar>`, then update the extractor JAR with `jar uf`. The [installation guide](../INSTALL.md) describes the current playback behavior.

<details>
<summary>Türkçe</summary>

v4.3 yaması, Android istemcisi başarısız olursa iOS, visionOS ve web istemcilerini dener. Hiçbir istemci akış verisi döndürmezse ilk hatayı yeniden fırlatır. `setStreamType` artık null değerleri de işleyebilir.

Yamalı sınıfı `javac --release 11 -cp <extractor-jar>` ile derleyip `jar uf` ile JAR dosyasına ekleyin.

</details>
