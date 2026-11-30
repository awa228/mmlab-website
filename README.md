# mmLAB website

白と余白を基調とする、日英対応の静的公式サイトです。サーバー処理、データベース、外部ライブラリ、トラッキングは使用しません。

## ローカル確認

生成済みHTMLは直接開けます。HTTPで確認する場合：

```sh
cd mmlab-website
python3 -m http.server 8000
```

http://localhost:8000/ を開きます。スマートフォン表示はブラウザーの開発ツールで確認してください。

## 編集と再生成

`site.json` がアプリ・連絡先・ポリシー本文の設定元です。Python 3で次を実行すると静的HTMLを再生成します。公開サーバーでPythonは不要です。

```sh
python3 -X utf8 tools/build.py
```

生成済みHTMLの直接編集は再生成で上書きされます。共通マークアップは `tools/build.py`、見た目は `assets/css/style.css`、動作は `assets/js/site.js` を編集します。

## Git / GitHub Pages

このフォルダをリポジトリルートにしてください。

```sh
git init -b main
git add .
git commit -m "Build mmLAB website"
```

GitHubで空の `mmlab-website` リポジトリを作成し、表示されるremote URLを登録してpushします。

```sh
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

リポジトリの Settings → Pages で Deploy from a branch、main、/(root) を選択します。公開URLは通常 `https://YOUR_ACCOUNT.github.io/mmlab-website/` です。Pages設定でHTTPSを有効にしてください。`.nojekyll` を同梱しています。相対パスを使用しているためプロジェクトサイトのサブディレクトリでも動作します。

## 公開前に必要な設定

- `contactEmail` を実際の問い合わせアドレスに設定して再生成。未設定時は架空の送信先を作らず「準備中」を表示します。
- 各アプリのプライバシーポリシーは確認用の下書きです。データ収集、SDK、広告、課金、第三者提供、子供の情報等を実装に照らして確定してください。広告や外部送信がないという断定も現時点では行っていません。
- `site.json` の各アプリの `effectiveDate`（制定日）・`updatedDate`（最終更新日）を実際の日付へ変更し、日英の全本文の確認後に `privacyConfirmed` を `true` にすると下書きの注意表示が消えます。再生成してください。
- 英文のアプリ名は仮訳です。ストアの正式名称と合わせてください。
- SVGは仮アイコンです。正式なアイコンへ差し替えてください。
- App Store公開後にURLを設定してください。審査提出と公開を区別し、初期状態は両アプリともComing Soonです。

## アプリ追加

1. `site.json` の `apps` に既存のアプリを複製して追加。
2. 一意の `id`（英数字とハイフン）、日英の名称・説明、アイコンの相対パス、`storeUrl`、日英ポリシー項目を入力。
3. `assets/icons/` に画像を置いて再生成。

一覧、日英紹介ページ、日英ポリシー、問い合わせ選択肢が生成されます。アプリ削除・ID変更時は古い `apps/<id>/` を手動で削除してください。

## プライバシーポリシー

`site.json` の各アプリの `privacy` 配列で `title` / `ja` / `titleEn` / `en` を編集して再生成します。項目追加も可能です。

直接登録用URL：

- `apps/hungry-dino/privacy.html`（日本語）
- `apps/hungry-dino/privacy-en.html`（英語）
- `apps/one-second-budget/privacy.html`（日本語）
- `apps/one-second-budget/privacy-en.html`（英語）

公開URLを先頭に付けてApp Store Connectに登録してください。確認用のまま登録しないでください。

## メール・App Storeリンク

`site.json` の `contactEmail` を変更して再生成します。各カード・紹介・ポリシーから問い合わせると対象アプリが選択され、メールの件名にアプリ名が入ります。

`storeUrl` を正式な `https://apps.apple.com/...` に設定して再生成すると、Coming SoonがApp Storeリンクに切り替わります。空欄ならComing Soonのままです。

## 構成

`index.html` / `en/index.html` はトップ、`contact/index.html` / `en/contact.html` は問い合わせ、`privacy/index.html` / `en/privacy.html` はポリシー一覧です。各 `apps/<id>/` には `index.html`、`index-en.html`、`privacy.html`、`privacy-en.html` を生成します。

## 検証

```sh
python3 -X utf8 tools/check.py
```

内部ファイル・アンカー、言語、画像、ページ数を確認します。外部App Storeの公開状態、メールの受信、実機表示は公開前に別途確認してください。

各アプリに `privacyUrl` を指定すると、日英の一覧・紹介ページのポリシーボタンとポリシー一覧はそのURLへ移動します。パクパクザウルスは https://awa228.github.io/privacy-policy.html を設定済みです。ローカルのポリシーファイルは編集用の下書きとして残っています。

1秒家計簿は提供された正式本文を `policyHtmlJa` に組み込み、対応する英訳を `policyHtmlEn` に収録しています。この2フィールドがある場合は一般の下書き項目より優先されます。更新日は `updatedDate` を編集してください。日本語の本文は提供HTMLの内容を保持しています。

## 追加済みの公開アプリ

あと何杯？、ガChat、1秒カロリー管理、1秒Todo、1秒体重管理を追加済みです。公開アプリを先に表示しています。名称は英語ページでも正式な日本語名を保持しています。追加した5本のアイコンはApp Store掲載画像を取得して `assets/icons/*.jpg` に保存しています。あと何杯？とガChatはストア掲載の既存ポリシーに接続しています。残り3本の登録済みNotionポリシーは取得できなかったため、ローカルには準備中の案内のみ掲載しています。本文または有効なURLが用意できたら `policyHtmlJa` / `policyHtmlEn` または `privacyUrl` を設定してください。

ストアのアイコンを変更した際は、このサイトのJPEGも差し替えてください。サイトはローカル画像を配信するため、閲覧のたびにAppleへ画像を取得しません。
