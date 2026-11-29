# Ordinarylawyer.github.io

https://ordinarylawyer.github.io/ のソースです。トップページは、公開している民事実務の Web アプリの一覧です。

## 中身

| パス | 内容 | 検索 |
|---|---|---|
| `index.html` | アプリの一覧（トップページ）。Search Console の所有確認用タグ（`google-site-verification`）があるので消さない | 出す |
| `og-image.png` | トップページの OGP 画像（1280×640）。`tools/make_og_image.py` で作る | ― |
| `icons/` | 一覧に出す各アプリのアイコン（各リポジトリの `site/apple-touch-icon.png` の複製） | ― |
| `sitemap.xml` | トップと各アプリのページ | ― |
| `robots.txt` | クロールは止めず、サイトマップの場所だけを示す | ― |
| `raspi5nas/` | 個人用ツール RasPi5NAS の説明とプライバシーポリシー（Google OAuth の同意画面に登録するページ） | 出さない（`noindex`） |
| `privacy.html` | 旧プライバシーポリシー。同意画面の登録を `raspi5nas/privacy.html` に変えたら削除する | 出さない（`noindex`） |

## アプリを足すとき

1. `icons/` にアイコン（180×180 程度）を置く。
2. `index.html` に一覧の項目を足し、`sitemap.xml` に URL を足す。
3. `tools/make_og_image.py` の `APPS` に足して、`uv run tools/make_og_image.py` で `og-image.png` を作り直す。

## 注意

- `robots.txt` で `/raspi5nas/` などのクロールを止めないこと。止めると Google がページの `noindex` を読めず、URL だけが検索結果に出ることがある。
- このサイトの `robots.txt` は、同じホストにある各アプリ（`/calc64/` など）にも効く。
