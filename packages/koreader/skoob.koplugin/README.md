<p align="center">
  <img src="assets/banner-v3-launch.png" alt="Skoob.koplugin v3.0.0 × KOReader" width="100%" />
</p>

<h1 align="center">Skoob.koplugin</h1>

<p align="center">
  <strong>Seu Skoob direto no KOReader — estante, citações, datas reais, metas, metadados e fila offline em uma interface limpa para e-ink e telas coloridas.</strong>
</p>

<p align="center">
  <a href="https://github.com/PedroMachado1/skoob.koplugin/releases/tag/v3.0.0"><img src="https://img.shields.io/badge/versão-3.0.0-1D9BF0.svg" alt="Versão 3.0.0" /></a>
  <img src="https://img.shields.io/badge/plataforma-KOReader-19A962.svg" alt="KOReader" />
  <img src="https://img.shields.io/badge/telas-E--ink%20%26%20Color-0372C6.svg" alt="E-ink & Color" />
  <img src="https://img.shields.io/badge/idioma-PT--BR%20%26%20EN-8B5CF6.svg" alt="PT-BR & EN" />
  <img src="https://img.shields.io/badge/licença-MIT-F5B301.svg" alt="Licença MIT" />
</p>

<p align="center">
  <a href="#-português-brasil">Português (BR)</a> •
  <a href="#-english">English</a> •
  <a href="#-instalação">Instalação</a> •
  <a href="CHANGELOG.md">Changelog</a> •
  <a href="https://github.com/PedroMachado1/skoob.koplugin/releases">Releases</a>
</p>

> **Aviso:** plugin comunitário não oficial, sem vínculo com o Skoob.
> *Unofficial community plugin, not affiliated with Skoob.*

---

## 🖼️ Conheça o visual da v3.0.0

<p align="center">
  <img src="assets/showcase-v3-telas.png" alt="Visão geral das 5 principais telas do Skoob.koplugin v3.0.0" width="100%" />
</p>

<details>
  <summary>Ver fotos reais no Kindle</summary>
  <br />
  <p align="center">
    <img src="assets/screenshots/reader-popup.jpg" width="31%" alt="Popup no leitor" />
    <img src="assets/screenshots/shelf-reading.jpg" width="31%" alt="Estante Lendo" />
    <img src="assets/screenshots/book-details.jpg" width="31%" alt="Detalhes do Livro" />
  </p>
  <p align="center">
    <img src="assets/screenshots/profile-goal.jpg" width="31%" alt="Perfil e Meta" />
    <img src="assets/screenshots/queue.jpg" width="31%" alt="Fila Offline" />
    <img src="assets/screenshots/menu.jpg" width="31%" alt="Menu do KOReader" />
  </p>
</details>

---

## 🇧🇷 Português (Brasil)

### ✨ Funcionalidades completas

| Área | O que você pode fazer |
| :--- | :--- |
| **Estante e Busca** | Navegue entre *Lendo*, *Quero ler*, *Lidos*, *Relendo* e *Abandonados* em **grade ou lista**, ordene, filtre, pesquise por título ou ISBN e **abra livros vinculados direto do Hub**. |
| **Detalhes e Avaliações** | Veja capa, título/subtítulo, autor, editora, ano, ISBN, **tempo estimado de leitura**, sinopse expansível, **nota média com distribuição 5★–1★** e histórico recente com spoiler ocultável. |
| **Citações ↔ Destaques** | Envie destaques direto do menu de seleção do KOReader (**Citar no Skoob**) com modal de prévia/edição, comentário opcional e as **7 cores oficiais do Skoob** mapeadas da cor do destaque. Gerencie tudo (criar, editar, excluir e envio em lote) na tela **Citações**, com fila offline e auto-envio opcional. |
| **Sincronização Inteligente** | Atualize progresso em páginas ou porcentagem, sincronize **datas reais de leitura** (extraídas do `statistics.sqlite3` ou editadas manualmente, incluindo releituras e livros antigos), proteja contra saltos e regressões, aproveite status/nota nativos do KOReader (`summary`), publique comentários (com spoiler opcional) e trabalhe **offline com fila ordenada**. |
| **Metadados e Capas** | Reutilize título/subtítulo, autor, sinopse, editora, ano, ISBN, gêneros/idioma e capa do Skoob no **sidecar do KOReader** (`custom_metadata.lua` + `cover.<ext>`), sem tocar no arquivo original — com backup automático e botão **Restaurar originais**. |
| **Perfil e Meta Anual** | Acompanhe o progresso da meta do ano, **Paginômetro**, sequência diária, média de notas, avaliações/resenhas do ano, **gráfico mensal** e top 3 gêneros mais lidos. |
| **Feito para E-ink & Color** | Interface de alto contraste (`paintTo`), rolagem fluida (swipe, scrollbar e botões físicos), popup compacto dentro do livro, paleta azul Skoob em telas coloridas, suporte completo a **modo noturno** e gesto superior para abrir a central do KOReader/ZenOS. |
| **Integrações & Login** | Integração opcional com **Z-Library** (`zlibrary.koplugin`, modos resultados de busca ou auto-download) e login com senha (contas antigas) ou **link no e-mail + QR Code local** (contas novas). |

#### ⚡ Ações rápidas no Dispatcher

Configure gestos ou atalhos em launchers como **ZenOS** e **SimpleUI**:

- `skoob_open_panel` — Abrir Painel Skoob
- `skoob_open_shelf` — Abrir Estante
- `skoob_open_profile` — Abrir Perfil e Meta
- `skoob_sync_now` — Sincronizar agora
- `skoob_link_book` — Vincular livro atual
- `skoob_set_status` — Alterar status de leitura

### 🆕 Novidades da v3.0.0

Grande atualização de auditoria, compatibilidade ao vivo com a API de produção do Skoob e endurecimento ponta a ponta nos 20 módulos Lua:

- **Compatibilidade real com a API do Skoob:** leitura correta de `authors`/`genres` em `{ items }`, `about.items` por `type` (`year`, `reading_time`), `time_since_posted` no histórico recente e filtro das suas próprias citações via `user.is_my_profile` + `item.text`.
- **Sync, autenticação e fila mais resilientes:** proteção contra portal cativo HTML, normalização de refresh `403`, limpeza de dados ao trocar conta/desvincular, proteção contra regressão de `rereading` em `404`, remoção de *poison pills* na fila, `pending_delete` para exclusões offline de citações, preservação de itens adicionados durante o *flush* e validação estrita de datas e JWT.
- **Metadados, capas, Z-Library e i18n:** evento `BookMetadataChanged`, gêneros separados por quebra de linha em `keywords`, checagem de *magic bytes*/*content-type* nas capas, retry seguro na busca do Z-Library, traduções avaliadas em tempo de renderização (troca de idioma imediata) e fallback `conntrack`/`state` no `iptables` do login por link.
- **Polimento visual e testes:** correção do modo noturno monocromático (sem dupla inversão — delegado ao KOReader), contraste aprimorado em cards/estrelas/barras de avaliação, helpers UTF-8 e 13 novos grupos de testes de regressão.

> Veja o histórico completo das versões anteriores (incluindo Citações na **v2.9.0** e Datas de leitura reais na **v2.8.0**) no [CHANGELOG.md](CHANGELOG.md).

### 📦 Instalação

**Pelas lojas:** pesquise `skoob.koplugin` no **AppStore**, **Storefront** ou **ZenPM**.

**Manual:**
1. Baixe `skoob.koplugin.zip` na página de [Releases](https://github.com/PedroMachado1/skoob.koplugin/releases).
2. Extraia a pasta `skoob.koplugin/` dentro de `plugins/` do KOReader:
   - **Kindle:** `/mnt/us/koreader/plugins/`
   - **Kobo:** `/.adds/koreader/plugins/`
   - **Android:** `/sdcard/koreader/plugins/`
   - **Linux:** `~/.config/koreader/plugins/`
3. Reinicie o KOReader e acesse **Ferramentas → Skoob → Abrir Painel Skoob**.

### 🔑 Como entrar

- **Contas antigas (com senha):** informe e-mail e senha e toque em **Entrar**.
- **Contas novas (sem senha):**
  1. Informe seu e-mail e toque em **Entrar com link no e-mail**.
  2. Escaneie o QR Code com o celular (mesma rede Wi-Fi).
  3. No e-mail do Skoob, **pressione e segure o botão “Acessar minha conta” e copie o link** (não apenas clique).
  4. Cole na página aberta pelo QR Code e toque em **Conectar Kindle** (ou feche o QR e cole manualmente no e-reader).

*(Opcionalmente, ative **Lembrar login** na tela de entrada para preencher seus dados automaticamente.)*

---

## 🇺🇸 English

### ✨ Key Features

| Area | What it does |
| :--- | :--- |
| **Bookshelf & Search** | Browse *Reading*, *Want to read*, *Read*, *Rereading*, and *Abandoned* shelves in **grid or list** view, sort, search by title/ISBN, and **open linked books directly from the Hub**. |
| **Book Details & Ratings** | Cover, title/subtitle, author, publisher, year, ISBN, **estimated reading time**, expandable synopsis, **community average rating with 5★–1★ distribution bars**, and recent reading history with tap-to-reveal spoilers. |
| **Quotes ↔ Highlights** | Send highlights straight from KOReader's `HighlightDialog` (**Quote on Skoob**) with a preview/edit modal, optional comment, and Skoob's **7 official card colors** mapped from your highlight color. Manage local highlights and your posted quotes (list, create, edit, delete, batch send) on the **Quotes** page with offline queue support and opt-in auto-send. |
| **Smart Sync & Offline Queue** | Auto-sync progress in pages or percentage, sync **real reading dates** (from `statistics.sqlite3` or manual editing, including older books and rereads), anti-jump and anti-regression guards, native KOReader `summary` status/rating sync, comments (with optional spoiler tag), and an ordered **offline queue**. |
| **Skoob Metadata & Covers** | Apply title/subtitle, author, synopsis, publisher, year, ISBN, genres/language, and cover to KOReader's sidecar (`custom_metadata.lua` + `cover.<ext>`) without modifying the original ebook — with automatic backup and one-tap **Restore originals**. |
| **Profile & Annual Goal** | Annual reading goal pace, Pagemeter, daily streak, average rating, yearly ratings/reviews, **monthly bar chart**, and top 3 genres. |
| **E-ink, Color & Night Mode** | Crisp direct `paintTo` UI, smooth scrolling, compact in-reader popup, Skoob blue palette on color screens, clean **night mode** (no monochrome double inversion), and top-edge swipe to open KOReader/ZenOS quick controls. |
| **Integrations & Sign-in** | Optional **Z-Library** bridge (`zlibrary.koplugin`, search results or auto-download mode), legacy password login, and **passwordless e-mail link + local Wi-Fi QR Code** login. |

#### ⚡ Dispatcher actions

`skoob_open_panel` • `skoob_open_shelf` • `skoob_open_profile` • `skoob_sync_now` • `skoob_link_book` • `skoob_set_status`

### 🆕 What's new in v3.0.0

- **Live production API compatibility:** unpacks `{ items }` wrappers for `authors`/`genres`, reads `about.items` by `type` (`year`, `reading_time`), aligns recent history with `time_since_posted`, and filters own quotes via `user.is_my_profile` + `item.text`.
- **Hardened sync, auth & offline queue:** captive-portal HTML detection, normalized `403` refresh handling, stale state cleanup on account switch/unlink, `rereading` `404` protection, queue poison-pill removal, offline quote `pending_delete` guard, mid-flush append preservation, and strict date/JWT validation.
- **Metadata, covers, Z-Library & i18n:** `BookMetadataChanged` broadcast, newline-separated `keywords`, image magic-byte/header validation for covers, resilient Z-Library search fallback, lazy render-time translations, and `conntrack`/`state` `iptables` fallback for link login.
- **E-ink polish & regression tests:** removed monochrome night-mode double inversion (delegated to KOReader), improved card/rating-bar spacing and contrast, UTF-8 canvas helpers, and 13 new regression test groups.

See [CHANGELOG.md](CHANGELOG.md) for earlier releases (including Quotes in **v2.9.0** and real reading dates in **v2.8.0**).

### 📦 Install & Sign in

Install via **AppStore**, **Storefront**, or **ZenPM**, or extract `skoob.koplugin.zip` from [Releases](https://github.com/PedroMachado1/skoob.koplugin/releases) into KOReader's `plugins/` folder and restart.

- **Legacy accounts:** sign in with e-mail and password.
- **Newer passwordless accounts:** use **Sign in with e-mail link** (scan the Wi-Fi QR code, press-and-hold **“Acessar minha conta”** in the Skoob e-mail to copy the URL, and paste it — or paste manually on the e-reader).

### 🛠️ Development & Tests

```bash
for f in skoob.koplugin/*.lua skoob.koplugin/l10n/*.lua tests/*.lua; do luajit -b "$f" /dev/null; done
luajit tests/test_skoob.lua
zip -r skoob.koplugin.zip skoob.koplugin -x "*.DS_Store"
```

## Licença / License

[MIT](LICENSE)
