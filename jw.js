sw.js
JS
vor 51 m
2 von 5
// Service Worker – cacht nur die App-Hülle, niemals Google-API-Antworten.
const CACHE = "todo-shell-v346";
const SHELL = ["./", "./index.html", "./manifest.webmanifest?v=2", "./icon-192.png?v=2", "./icon-512.png?v=2", "./favicon-32.png?v=2"];

self.addEventListener("install", (e) => {
    e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
    e.waitUntil(
        caches.keys().then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
        ).then(() => self.clients.claim())
    );
});

self.addEventListener("fetch", (e) => {
    const url = new URL(e.request.url);
    // Google-Domains (APIs, Auth) immer direkt aus dem Netz – nie cachen.
    if (url.hostname.endsWith("googleapis.com") ||
        url.hostname.endsWith("google.com") ||
        url.hostname.endsWith("gstatic.com")) {
        return;
        }
        if (e.request.method !== "GET") return;

        // Die Seite selbst: erst Netz, dann Cache. So sind Änderungen sofort sichtbar.
        const isHTML = e.request.mode === "navigate" ||
        url.pathname.endsWith("/") ||
        url.pathname.endsWith("/index.html");
    if (isHTML) {
        e.respondWith(
            fetch(e.request).then((res) => {
                if (res && res.ok) {
                    const copy = res.clone();
                    caches.open(CACHE).then((c) => c.put(e.request, copy));
                }
                return res;
            }).catch(() => caches.match(e.request).then((c) => c || caches.match("./index.html")))
        );
        return;
    }

    // Übrige App-Hülle (Icons, Manifest): erst Netz, dann Cache.
    e.respondWith(
        caches.match(e.request).then((cached) => {
            return fetch(e.request).then((res) => {
                if (res && res.ok) {
                    const copy = res.clone();
                    caches.open(CACHE).then((c) => c.put(e.request, copy));
                }
                return res;
            }).catch(() => cached);
        })
    );
});

18:07

Ich schaue mir zuerst an, wie die Dauerbrenner in ToDo und der Abgleich mit Zeit gebaut sind.
18:07
vor 51 m

Aktuelle Fassungen von ToDo und Zeit sichten

Kurzläufer in ToDo einbauen (Stufen, Wiedervorlage, Archiv, Priorität, Fokus) und testen

Übergabe der Job-Kurzläufer an Zeit über die ToDo-Tabelle in Google Drive

Zeit testen

HTML und Linux-Pakete bauen, Aufbauhinweise schreiben

Die Kurzläufer sind fertig, im ToDo 0.67 (Seite v346) und in Seifferts Zeit 2.77. Beide Apps liegen als HTML und als Linux-Paket im Anhang. Hochladen ins GitHub musst du selbst, von hier aus habe ich keinen Schreibzugriff. Im ToDo gehören index.html und sw.js zusammen. Wichtig: Im GitHub liegt noch das ältere ToDo v344. Die Fassung im Anhang enthält auch die Krank- und Entfall-Änderungen aus v345.

So funktioniert es im ToDo: Jeder Kurzläufer hat die Knöpfe A begonnen, B dran gearbeitet und C abschließen. B kannst du mehrfach drücken, es zählt mit. Mit dem ersten Druck am Tag gilt der Kurzläufer für heute als erledigt, am nächsten Tag liegt er wieder vor. Wenn du dich verklickst, nimmt der Knopf −1 den letzten Druck zurück. C fragt einmal nach und legt den Kurzläufer ins Archiv. Dort kannst du ihn wieder öffnen.

Kurzläufer haben eine Priorität. Sie stehen in Heute, im Fokus und in der Liste Prioritäten direkt unter den Dauerbrennern. Unter Listen gibt es außerdem die eigene Liste Kurzläufer mit dem Archiv. Bearbeiten geht überall über Bearb. oder das Menü. Anlegen kannst du sie über den Blitz-Knopf mit der Kategorie Kurzläufer, dort wählst du auch den Tag aus.

In Zeit erscheinen alle Kurzläufer mit dem Tag EvT, Herder oder Job. Sie stehen in Heute und unter Auswertung, Arbeitszeit, jeweils mit Stand und Wiedervorlage. In der Tagestabelle steht, an welchen Kurzläufern du an welchem Tag gearbeitet hast. Mit dem Knopf Fokus startest du direkt eine Messung. Die Zeit liest die Daten über die ToDo-Tabelle in Google Drive, so wie schon bei den Fokus-Sitzungen. Ein Druck auf B hat keine Dauer. In die Arbeitszeitsumme kommen deshalb weiterhin nur Fokus-Sitzungen mit EvT, Herder oder Job.

Drei Punkte habe ich so gedeutet, bitte bestätigen: “IVT” als EvT. Job zählt wie bei den Fokus-Sitzungen mit. “Einmal in der Liste auftauchen” als eigene Liste Kurzläufer.

Getestet habe ich in einer Testumgebung mit nachgebauten Daten. Für das ToDo waren es 32 Prüfungen, für Zeit 16 Prüfungen im Browser und 6 für die Linux-Anbindung. Alle bisherigen Paket-Tests laufen ebenfalls durch. Gegen deine echte Google-Tabelle und auf deinem Rechner ist es noch nicht geprüft. Die Aufbauhinweise stehen in ToDo Kurzläufer und Zeit.
html

index.html
js

sw.js
gz

seiffert-todo.tar.gz
html

zeit.html
gz

seiffert-zeit.tar.gz
vor 51 m


