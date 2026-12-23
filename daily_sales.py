# 【日付ごとに売上金額を集計するプログラム】

with open("sales_by_date.txt", "r", encoding="utf-8") as file:  # sales_by_date.txt を作成し、読み込みモードで開く
    lines = file.readlines()    # file.readlines()（ファイル・リードラインズ）：ファイルの内容を1行ずつ読み込んで、lines（ラインズ）という箱に入れておく

daily_totals = {}       # daily_totals（デイリー・トータルズ）：日付ごとの合計金額を｛｝(波括弧は空の辞書を作る記号：名前と値をセットで管理する入れ物) に入れる

for line in lines:  # 二つ上のコードで lines = file.readlines() で linesの箱の中に保管した５行のデータを１行ずつ line という箱に入れて処理をする
    date, name, amount = line.strip().split(",")    # 日付・商品名・金額 を分けてそれぞれの箱に入れる。strip()（ストリップ：行の前後にある余分な空白や改行を取り除く）split(",")（スプリット：カンマの一でデータを分ける）

    amount = int(amount)    # amount(アマウント：金額を入れている箱) に入っている数を整数に変換する

    if date in daily_totals:            # もし daily_totals（デイリー・トータルズ）：日付ごとの合計を入れる辞書 に同じ日付があったら
        daily_totals[date] += amount    # amount（アマウント：金額を入れておく箱）の中に入っている金額に、新しい金額を足す。
    else:
        daily_totals[date] = amount      # 日付が無ければ、新しく日付と金額を登録する

with open("daily_sales_report.txt", "w", encoding="utf-8") as file:     # daily_sales_report.txt（デイリー・セールス・レポート）：日別売上集計結果を保存するファイルを書き込みモードで開く
    for date, total in daily_totals.items():    # 日付を入れる箱と合計金額を入れる箱から、items()（アイテムズ：辞書から「名前と値」の組み合わせを取り出す機能）を使って一組ずつ取り出す
        file.write(f"{date}:{total:,}円\n")     # file.write()（ファイル・ライト）：ファイルに文字を書き込む機能


