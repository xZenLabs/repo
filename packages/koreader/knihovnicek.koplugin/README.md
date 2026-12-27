# Knihovníček.koplugin pre KOReader

**Slovensky** · [Česky](README.cs.md) · [English](README.en.md)

### 📚 Požičiavajte si e-knihy z knižnice rovno v čítačke. Funguje so slovenskými aj českými knižnicami!

Požičiavajte si e-knihy z **slovenských a českých knižníc** (cez Palmknihy)
a majte ich v čítačke na jedno ťuknutie – bez počítača, bez kábla, bez
preposielania súborov. Výpožičky sa stiahnu rovno do KOReaderu a po vypršaní
lehoty sa samy upratajú.

Knihovníček.koplugin je samostatný plugin pre [KOReader](https://koreader.rocks/). Nepotrebuje
žiadny server ani počítač: s Palmknihy a katalógom knižnice komunikuje priamo
z čítačky. Ak máte čítačku PocketBook a KOReader nepoužívate, je tu aj samostatná
aplikácia [Knihovníček pre PocketBook](https://github.com/misko903/knihovnicek).

Čo vie:

- **Moje výpožičky** – zoznam výpožičiek z Palmknihy s formátom, veľkosťou
  a dátumom vypršania. Otvorí sa aj bez internetu. Knihu stiahnete, otvoríte alebo
  zmažete; tú, ktorej skončila lehota, si môžete požičať znova,
- **Stiahnuť nové výpožičky** – stiahne všetky e-knihy, ktoré ešte nemáte, a ponúkne
  aj tie, ktoré ste zmazali a ešte neprepadli. Po výpadku Wi-Fi pokračuje, keď je
  čítačka znova online,
- **Končiace výpožičky** – tri dni pred koncom lehoty vás upozorní v menu pluginu,
- **Zmazať prepadnuté knihy** – zmaže súbory výpožičiek, ktorým skončila lehota,
- **Hľadať v katalógu knižnice** – vyhľadá e-knihy podľa názvu aj autora a pamätá si
  posledné hľadania (dlhým podržaním hľadanie upravíte). Pri knihe ukáže popis,
  formát a obálku, označí tie, ktoré už máte požičané, a pri knižniciach, kde sa to
  dá zistiť, aj koľko z povolených výpožičiek máte,
- **Požičať** – knihu požičia v knižnici, počká, kým sa objaví v Palmknihy (zvyčajne
  asi minútu), a stiahne ju,
- **Na neskôr** – zoznam kníh, ktoré si chcete požičať inokedy (najviac 100).

## Knižnice

V plugine je zoznam 331 slovenských a českých knižníc, rovnaký ako v aplikácii
Knihovníček pre PocketBook. Knižnicu nájdete podľa mesta alebo kraja, prípadne
zadáte adresu jej katalógu. Môžete ich mať aj viac: každá si pamätá svoje heslo
a prepnete ich v **Moje knižnice** (dlhým podržaním knižnicu odoberiete).

| Katalóg | Hľadanie | Požičanie |
| --- | --- | --- |
| Tritius | áno | áno, e-mailom z Palmknihy a heslom do knižnice |
| DaWinci | áno | áno, číslom preukazu a heslom; poplatok alebo podmienky knižnice plugin ukáže vopred |
| ARL, Knihovny.cz | áno | na webe knižnice, plugin ukáže QR kód pre mobil |
| katalógy s overením „nie som robot“ | nie | na webe knižnice, plugin ukáže QR kód pre mobil |

Novší zoznam knižníc si plugin sťahuje z GitHubu a prijme ho len s podpisom autora.

Rozhranie je v slovenčine, češtine a angličtine podľa jazyka KOReaderu.

## Pôvod a poďakovanie

Pôvodný projekt [Neknihy](https://github.com/thalman/neknihy), z ktorého
vychádza komunikácia s Palmknihy, vytvoril **Tomáš Halman** ([@thalman](https://github.com/thalman)).
Tento plugin vznikol ako súčasť forku [Neknihy NextGen](https://github.com/misko903/neknihy)
(autor forku: misko903).

## Inštalácia

1. Stiahnite `knihovnicek.koplugin.zip` z [Releases](../../releases), rozbaľte ho a priečinok `knihovnicek.koplugin` skopírujte do priečinka `plugins` v KOReaderi
   (na Kobo `.adds/koreader/plugins/`, na Kindle `koreader/plugins/`,
   na PocketBook `applications/koreader/plugins/`, v Androide
   `koreader/plugins/` v úložisku).
2. Reštartujte KOReader. Plugin sa objaví v hornom menu
   (ikona ozubeného kolesa → **Nástroje** → **Knihovníček**).

## Aktualizácie

Plugin sa vie aktualizovať sám z najnovšieho vydania na GitHube: ťuknite na **Knihovníček →
Nainštalovaná verzia**. Raz denne (len keď je čítačka už online) ho
skontroluje aj automaticky; vypnete to v **Nastavenia → Kontrolovať aktualizácie
automaticky**. Pred inštaláciou sa vždy pýta; po aktualizácii treba reštartovať KOReader.

## Nastavenie

V menu **Knihovníček → Nastavenia** zadajte:

| Položka | Význam |
| --- | --- |
| E-mail / heslo Palmknihy | prihlásenie do účtu Palmknihy (potrebné pre výpožičky a sťahovanie) |
| Priečinok pre stiahnuté knihy | predvolene `Knihovnicek` v domovskom priečinku KOReaderu |
| Knižnica | katalóg, v ktorom sa hľadá a požičiava |
| Číslo preukazu | len pre knižnice s katalógom DaWinci |
| Heslo do katalógu | nepovinné heslo do katalógu knižnice (potrebné len na požičiavanie z katalógu, na hľadanie ani sťahovanie nie je nutné); v katalógoch Tritius sa prihlasovacie meno preberá z e-mailu Palmknihy, preto musí byť e-mail v knižnici a v Palmknihy rovnaký |

> **Heslo do katalógu je nepovinné.** Bez neho plugin hľadá aj sťahuje
> vypožičané knihy, len ich nevie v knižnici požičať.

Údaje sa ukladajú v súbore `knihovnicek.lua` v priečinku nastavení KOReaderu
ako obyčajný text.

V nastaveniach sa dá ešte zapnúť:

- **Mazať prepadnuté knihy automaticky** – vždy, keď sa otvorí prehliadač súborov,
- **Sťahovať nové výpožičky automaticky, keď je čítačka online** – raz po
  spustení KOReaderu; Wi-Fi kvôli tomu plugin sám nezapína,

a nájdete tam aj:

- **Nahlásiť chybu** – QR kód alebo odkaz na formulár na GitHube s vyplneným modelom čítačky
  a verziami. Plugin sám nič neodosiela; stránka je verejná, heslo tam nepíšte,
- **Zabudnúť prihlásenie** – zmaže prihlásenie do Palmknihy a všetkých knižníc, históriu
  hľadania aj zoznam Na neskôr. Stiahnuté knihy zostanú.

## Ako sa požičiavajú e-knihy

E-knihu si môžete požičať priamo v plugine alebo na webovej stránke svojej
knižnice; takú výpožičku potom stiahnete cez **Stiahnuť nové výpožičky**. Návod na registráciu a požičiavanie
e-kníh (vrátane prepojenia knižničného účtu s Palmknihy) nájdete na webovej
stránke vašej knižnice.

## Obmedzenia

Plugin zatiaľ:

- pracuje len s e-knihami (audioknihy KOReader neprehráva),
- v katalógoch ARL a na Knihovny.cz len hľadá, požičať treba na webe knižnice.

Aktívnu výpožičku, ktorej súbor zmažete, plugin skryje až do vypršania lehoty,
takže sa už sama nesťahuje. Znova ju stiahnete na konci zoznamu Moje výpožičky.

## Vývoj

Čisté moduly (všetky `nk_*.lua` okrem `nk_ui_*.lua`) a priebeh obrazoviek sa dajú
testovať v LuaJIT bez KOReaderu:

```bash
luajit tests/run.lua
```

Skutočné obrazovky bežia len v KOReaderi.
