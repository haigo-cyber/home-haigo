JS
vor 17 Std.
2 von 5
// Service Worker – cacht nur die App-Hülle, niemals Google-API-Antworten.
const CACHE = "todo-shell-v348";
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
 

Erledigt, das ist ToDo 0.68 (Seite v347). In der Heute-Ansicht stehen Kurzläufer mit Priorität 8, 9 oder 10 jetzt im Abschnitt Wichtige Kurzläufer über den Dauerbrennern. Alle anderen Kurzläufer folgen darunter im Abschnitt Weitere Kurzläufer. Kurzläufer mit genau Priorität 7 bleiben also unten.

Den Fokus und die Listen habe ich nicht geändert, weil du nur die Heute-Ansicht genannt hast. Wenn die Reihenfolge im Fokus genauso sein soll, sag kurz Bescheid.

Das Paket ist in der Testumgebung durchgelaufen, mit 35 Prüfungen und ohne Fehler. Fürs GitHub brauchst du index.html und sw.js, das Linux-Paket liegt im Anhang. Zeit 2.77 bleibt unverändert.

vor 54 m

OK. Und ich brauche auch die Dauerläufer mit den entsprechenden Tags als Auswahl in Fokus

vor 51 m

Beides ist erledigt, das ist Seifferts Zeit 2.78. Im Fokus steht jetzt vor "Woran arbeite ich?" ein Auswahlfeld. Das gilt sowohl in Heute als auch unter Heute, Fokus. Du hast zwei Möglichkeiten:

a) Mit "Neu eintragen …" schreibst du wie bisher frei etwas hinein.
b) Du wählst einen offenen Kurzläufer oder einen Dauerbrenner aus dem ToDo. Angeboten werden die mit dem Tag EvT, Herder oder Job, getrennt in zwei Gruppen und nach Priorität sortiert.

Bei b) werden Titel und Schule automatisch gesetzt. Die Sitzung wird außerdem dem Eintrag im ToDo zugeordnet und zählt wie gewohnt zur Arbeitszeit. "Dauerläufer" habe ich als Dauerbrenner verstanden. Falls du etwas anderes gemeint hast, sag kurz Bescheid.

Getestet habe ich in der Testumgebung, mit 28 Prüfungen im Browser und allen Paket-Tests, ohne Fehler. Mit deinen echten Google-Daten ist es noch nicht geprüft. Das ToDo bleibt bei 0.68 aus der letzten Nachricht, ins GitHub kommen dazu zeit.html und das Linux-Paket aus dem Anhang.

html

zeit.html

gz

seiffert-zeit.tar.gz

vor 49 m

Erkläre mir bitte, ob, wenn ich in Zeit einen Task aus Kurzläufer bearbeite, der noch nicht begonnen wurde, dieser in ToDo dann als begonnen markiert ist

vor 5 m

Nein, in den aktuellen Fassungen ToDo 0.68 und Zeit 2.78 passiert das nicht. Wenn du in Zeit einen Kurzläufer im Fokus wählst und misst, entsteht nur eine Fokus-Sitzung. Sie trägt den Titel, die Schule und einen Verweis auf den Kurzläufer und geht über das Blatt Fokus der ToDo-Tabelle ins ToDo. Dort zählt sie für die Punkte und für die Fokus-Zeit.

Den Stand des Kurzläufers ändert sie aber nicht. Zeit liest die Kurzläufer nur und schreibt nichts in das Blatt Tasks zurück. Im ToDo ändert sich der Stand nur über die Knöpfe A, B und C oder über das Formular. Ein noch nicht begonnener Kurzläufer bleibt deshalb im ToDo "noch nicht begonnen". Auch "dran gearbeitet" wird dadurch nicht gezählt.

Ich kann das nachrüsten: Das ToDo würde beim Abgleich jede Sitzung aus Zeit mit Verweis auf einen Kurzläufer so behandeln wie einen Druck auf B. Der Kurzläufer gälte dann als begonnen, an dem Tag als dran gearbeitet und läge am nächsten Tag wieder vor. Soll ich das so bauen?

vor 5 m

Ja

vor 4 m

Ist eingebaut, das ToDo ist jetzt 0.69 (Seite v348). Wenn du in Zeit Fokus-Zeit auf einen Kurzläufer misst, wertet das ToDo das wie einen Druck auf B. Der Kurzläufer gilt dann als begonnen und für diesen Tag als "dran gearbeitet". Für heute ist er erledigt, morgen liegt er wieder vor.

Mehrere Sitzungen am selben Tag zählen nur einmal. Abgeschlossene Kurzläufer bleiben im Archiv. Das ToDo holt die Sitzungen beim Start, danach alle 2 Minuten und wenn du ins Fenster zurückkehrst. Berücksichtigt werden Sitzungen der letzten 14 Tage. Nimmst du einen solchen Tag mit −1 zurück, bleibt er zurückgenommen.

In der Testumgebung liefen 39 Prüfungen und ein kompletter Abgleich mit nachgebauter Tabelle ohne Fehler. Zeit bleibt bei 2.78. Neu ins GitHub kommen index.html und sw.js, das Linux-Paket liegt im Anhang.

html

index.html

js

sw.js

gz

seiffert-todo.tar.gz

vor 3 m


