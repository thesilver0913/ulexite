# Ulexite 公式サイト

Ulexite の公式サイトです。**公開 URL: https://thesilver0913.github.io/ulexite/**

- 静的な HTML・CSS と、小さな JavaScript。サイトのビルドはなし（アプリ個別ページだけ `tools/build-app-pages.py` で生成）
- 外部のフォント・解析は読み込まない（プライバシーポリシーを簡単に保つため）
- ページ：トップ（Ulexite の入り口）、`tv/`（Ulexite TV の紹介・入手・必要環境）、`apps/`（アプリストアと個別ページ）、`support/`（サポートの入り口）、導入ガイド、開発者ガイド（1・2・3・4・6・7・8・9章）、リリースノート、不具合の報告
- アプリのアイコンと画面の画像は `assets/img/apps/`。新しいアプリの分がなければ、カタログの絵と色を使う
- 色は紙の白と濃い青。ロゴは `assets/img/logo/`。共通の見た目は `assets/css/site.css`、トップ・TV・アプリ・サポートだけの見た目は `assets/css/pages.css`
- **メニューとフッターは `tools/build-shell.py` が全ページに入れる**。各ページの HTML を直接直さず、このファイルを直して `python tools/build-shell.py` を実行する（CSS・JS の `?v=` もここでそろえる）。開閉の動きは `assets/js/nav.js`
- 以前のトップの `#get`・`#features`・`#apps` は、`index.html` の最後のスクリプトが `tv/index.html` へ移す
- `assets/img/tv/`・`assets/img/store/` の画像は 3D の描画とイメージ画面。VRChat で撮影した写真ができたら差し替える
- アプリの一覧は `assets/js/store.js` が `https://thesilver0913.github.io/ulexite-store/v1/store.json` を読みます。個別ページは `python tools/build-app-pages.py <store.json>` で生成（本文も `store.js` が描画。生成のあと `build-shell.py` も実行）
- ページの確認：`python tools/check.py`（リンク切れ・`id` の重複・タグの対応）
