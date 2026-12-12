# GOES BLACK

Python のレトロゲームエンジン [Pyxel](https://github.com/kitao/pyxel) で作ったゲームです。

## 遊び方

- **ブラウザ**：（ここに GitHub Pages の URL を貼ってください）
- **Windows**：[Releases](../../releases) から zip をダウンロードし、展開して `game.exe` を実行してください。
  「WindowsによってPCが保護されました」と出た場合は、内容を確認のうえ「詳細情報」→「実行」を選んでください。

## 操作

| 操作 | キー |
| --- | --- |
| 移動・選択 | 矢印キー / WASD / 十字ボタン |
| 決定・アクション | Z / M / Aボタン |

## セーブデータ

- ブラウザ版：ページを開いている間だけ残ります（再読み込みや閉じると消えます）。
- Windows版：`ユーザーフォルダ\.pyxel\goesblack\goesblack\save_data.json` に保存されます。

## ソースから動かす

```
pip install pyxel
python game/Game.py
```

## ライセンス

[MIT License](LICENSE)
