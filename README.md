# Ordinarylawyer.github.io

https://ordinarylawyer.github.io/ のソースです。トップページは、公開している民事実務の Web アプリの一覧です。

## 中身

| パス | 内容 | 検索 |
|---|---|---|
| `index.html` | アプリの一覧（トップページ）。Search Console の所有確認用タグ（`google-site-verification`）があるので消さない | 出す |
| `favicon-32.png`・`icon-192.png`・`icon-512.png`・`apple-touch-icon.png` | サイトのアイコン（元は `tools/icon/icon.svg`） | ― |
| `og-image.png` | トップページの OGP 画像（1280×640）。`tools/icon/social-preview.png` の複製 | ― |
| `tools/icon/` | アイコンとソーシャルプレビューの元の SVG と、リポジトリの Social preview 用の PNG | ― |
| `icons/` | 一覧に出す各アプリのアイコン（各リポジトリの `site/apple-touch-icon.png` の複製） | ― |
| `sitemap.xml` | トップと各アプリのページ | ― |
| `robots.txt` | クロールは止めず、サイトマップの場所だけを示す | ― |
| `googlef5865d54ca2f7b5d.html` | Search Console の所有権確認用ファイル（トップのタグの予備）。中身を変えず、消さない | ― |
| `raspi5nas/` | 個人用ツール RasPi5NAS の説明とプライバシーポリシー（Google OAuth の同意画面に登録するページ） | 出さない（`noindex`） |

## アプリを足すとき

1. `icons/` にアイコン（180×180 程度）を置く。
2. `index.html` に一覧の項目を足し（リンクには `target="_blank" rel="noopener"` を付ける）、`sitemap.xml` に URL を足す。
3. `tools/icon/social-preview.svg` にアイコンを足し、PNG（1280×640）に書き出して `tools/icon/social-preview.png` と `og-image.png` を差し替える。SVG はブラウザで直接開いて書き出す（`<img>` に入れると中のアイコン画像が読み込まれない）。例：
   `google-chrome --headless=new --window-size=1280,640 --screenshot=tools/icon/social-preview.png tools/icon/social-preview.svg`

## 注意

- `robots.txt` で `/raspi5nas/` などのクロールを止めないこと。止めると Google がページの `noindex` を読めず、URL だけが検索結果に出ることがある。
- このサイトの `robots.txt` は、同じホストにある各アプリ（`/calc64/` など）にも効く。
- 閲覧数の把握のため、トップの `index.html` だけに Cloudflare Web Analytics のビーコン（`</body>` の直前）を入れている。`raspi5nas/` と各アプリには入れていない。
